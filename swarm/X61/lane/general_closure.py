"""Screw closure for asymmetric periodic B shots, composing local SE(3) transfers."""
import argparse,ctypes,json,warnings
import numpy as np
from closure import slib,ref
from shooting import dbl,ints,circle_seed
from switch import MSection,features
from asym_search import seeds
slib.batchframe.argtypes=[ctypes.c_int,dbl,dbl,ctypes.c_double,ctypes.c_int,dbl,ints]

def sk(Q):
    return np.stack([Q[...,2,1]-Q[...,1,2],Q[...,0,2]-Q[...,2,0],Q[...,1,0]-Q[...,0,1]],axis=-1)
class Spatial(MSection):
    def __init__(self,seed,steps=48):
        super().__init__('B',seed,steps=steps)
        self.target=np.zeros(2)
    def transfer(self,v,independent=False):
        z,p,h=self.unpack(v)
        G=np.empty((self.M,4,4))
        if independent:
            for i,st in enumerate(z):
                Y=ref(st,p,h/self.M,2,tol=8e-13)[-1]
                G[i]=np.eye(4);G[i,:3,:3]=Y[6:15].reshape(3,3).T;G[i,:3,3]=Y[15:]
            return G,h,True
        ok=np.empty(self.M,dtype=np.int32)
        slib.batchframe(self.M,np.ascontiguousarray(z),p,h/self.M,self.steps,G,ok)
        return G,h,ok.all()
    def observe(self,G,h,ok=True):
        Q=G[:3,:3];v=G[:3,3]
        return np.array([(np.trace(Q)-1)/2,(v@sk(Q))/(2*h)])+(0 if ok else 1e3)
    def pieces(self,v,need_jac):
        rr=super().pieces(v,need_jac)
        G,h,ok=self.transfer(v)
        pre=[np.eye(4)]
        for M in G:pre.append(pre[-1]@M)
        P=pre[-1];ob=self.observe(P,h,ok)
        if not need_jac:return np.r_[rr,ob-self.target]
        post=[None]*self.M;post[-1]=np.eye(4)
        for i in range(self.M-1,0,-1):post[i-1]=G[i]@post[i]
        pre=np.array(pre[:-1]);post=np.array(post)
        jac=np.zeros((2,len(v)))
        for j in range(self.gdim+self.nstate):
            ids=np.array([j]) if j<self.gdim else np.arange(j,len(v),self.nstate)
            eps=4e-7*np.maximum(1.,abs(v[ids]))
            vv=v.copy();vv[ids]+=eps
            G1,h1,ok1=self.transfer(vv)
            diff=pre@(G1-G)@post
            if j<self.gdim:
                dP=diff.sum(axis=0,keepdims=True)/eps[0]
            else:
                dP=diff[1:]/eps[:,None,None]
            jac[0,ids]=np.trace(dP[:,:3,:3],axis1=1,axis2=2)/2
            jac[1,ids]=(dP[:,:3,3]@sk(P[:3,:3])+sk(dP[:,:3,:3])@P[:3,3])/(2*h)
            if j==1:jac[1,ids]-=ob[1]
        return np.vstack([rr,jac])

    def motion(self,v,independent=False):
        G,h,ok=self.transfer(v,independent)
        P=np.eye(4)
        for M in G:P=P@M
        ob=self.observe(P,h,ok)
        angle=np.arccos(np.clip(ob[0],-1,1))
        return ob,angle/(2*np.pi),ob[1]*h/max(1e-10,np.sin(angle))
def one(i,row,fp):
    old=MSection('B',circle_seed(.5,1.,row['M']))
    start=old.unpack(np.array(row['v']))
    # Downsample the already-matched, uniform 48-node mesh.
    s=Spatial((start[0][::2],start[1],start[2]),steps=80)
    ob,turn,dr=s.motion(s.z0)
    if abs(np.sin(2*np.pi*turn))<.055:return
    opts=[1/8,1/7,1/6,1/5,2/9,1/4,2/7,3/10,1/3,3/8,2/5,3/7,4/9]
    qq=sorted(opts,key=lambda q:abs(q-turn))[:3]
    for k,targ in enumerate(qq):
        v=s.z0.copy();s.target=ob.copy();t0=ob
        for lam in [.12,.32,.58,.82,1.]:
            s.target=(1-lam)*t0+lam*np.array([np.cos(2*np.pi*targ),0.])
            v,r=s.solve(v,maxeval=80,bounds={0:(-.995,.995),1:(np.log(.2),np.log(35))},tol=2e-11)
            norm=np.linalg.norm(r.fun)
            met=s.metrics(v,nout=16,refine=6)
            rec=dict(i=i,source=row['i'],initialturn=turn,initialdrift=dr,target=targ,fraction=lam,M=s.M,
                     cost=norm,v=v.tolist(),ss=s.ss.tolist(),**features(s,v),**met)
            if lam==1 and norm<1e-6 and met.get('scaled_gap',1e8)<1e-5:
                obs,angle,drift=s.motion(v,independent=True)
                rec.update(checkturn=angle,checkdrift=drift,cosmiss=abs(obs[0]-s.target[0]))
            fp.write(json.dumps(rec)+'\n');fp.flush()
            if norm>1e-6 or met.get('scaled_gap',1e8)>1e-5:break
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    rows=seeds()
    with open(f'runs/generalclose_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rows),a.shards):
            try:one(i,rows[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
