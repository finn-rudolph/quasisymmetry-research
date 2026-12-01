"""Follow doubled, symmetric B returns from simple even-to-odd half-map crossings."""
import argparse,glob,json,warnings
import numpy as np
from scipy.optimize import brentq
from bifurcation import state,border,fix
from shooting import Shoot,flow,Kval

class Double(Shoot):
    def __init__(self,seed,idx,steps=64):
        self.observable=idx
        super().__init__('A',seed,steps=steps)
        self.endcols=np.array([1,2,5,idx])
        self.delta=0.
    def unpack(self,v):
        z,p,h=super().unpack(v);z[0,0]=4*(1-z[0,3]**2)
        return z,p,h
    def observation(self,z,par):return Kval(z,par)
    def pieces(self,v,need_jac):
        r=super().pieces(v,need_jac)
        if not need_jac:r[-1]-=self.delta/self.ss[self.observable]
        return r
    def metrics(self,v):
        z,p,h=self.unpack(v)
        O,ok=flow(z,p,h/self.M,24,16)
        if not all(ok):return {}
        gap=O[:,-1]-np.roll(z,-1,axis=0)
        match=np.r_[(gap/self.ss)[:-1,:].ravel(),gap[-1,[1,2,5]]/self.ss[[1,2,5]]]
        Z=np.concatenate([z[:,None],O],axis=1).reshape(-1,6)
        K=Kval(Z,p)
        return dict(scaled_gap=max(abs(match)),Kmax=max(abs(K)),spread=np.ptp(K),
                    contrast=gap[-1,self.observable],delta=self.delta,Rmin=np.min(Z[:,2]**2+Z[:,3]**2),
                    Eerr=max(abs(Z[:,2]**2+Z[:,3]**2+Z[:,0]/4-1)),
                    wmin=Z[:,0].min(),wmax=Z[:,0].max(),h=h,par=p.tolist())
def get(rec):
    p,q=np.array(rec['P']),np.array(rec['prev'])
    def ev(t):
        P,err=fix(q+t*(p-q),[0,1],n=1120)
        de=border(P,1120)
        if de is None or err>1e-8:raise ValueError('half return')
        return P,de[0]
    t=brentq(lambda t:ev(t)[1],0.,1.,xtol=2e-9)
    return ev(t)
def mesh(P,M=24):
    z,p,h=state(P)
    zz=np.tile(z,(4,1));ss=np.array([.18,max(.22,abs(z[4]))])
    for j,k in enumerate([3,4]):
        zz[j,k]+=1e-5*ss[j];zz[j+2,k]-=1e-5*ss[j]
    zz[:,0]=4*(1-zz[:,3]**2)
    Y,ok=flow(zz,p,h,1440)
    if not all(ok):raise ValueError('half variation')
    B=((Y[:2,0]-Y[2:,0])/(2e-5))[:,[3,4]].T
    ker=np.linalg.svd(B)[2][-1]*ss
    hprof,ok=flow(z,p,h,120,M//2)
    if not ok[0]:raise ValueError('mesh')
    profile=np.vstack([z,hprof[0]])
    zz=np.vstack((profile,profile[-2:0:-1]*np.array([1,-1,-1,1,1,-1])))
    return (zz,p,2*h),ker,ss

def one(i,rec,fp):
    P,de=get(rec)
    if abs(de)>1e-6:
        fp.write(json.dumps(dict(i=i,status='no root',det=de))+'\n');return
    seed,ker,ss=mesh(P)
    j=int(np.argmax(abs(ker/ss)))
    s=Double(seed,[3,4][j])
    v=s.z0.copy();hold=1-rec['which']
    for k,amp in enumerate([.018,.045,.09,.16,.26,.40,.60,.85,1.1,1.45,1.9,2.5]):
        s.delta=-2*ker[j]*amp
        if k==0:
            v[0]+=amp*ker[0];v[5]+=amp*ker[1]
        # Set the held parameter to the unperturbed value.
        v[hold]=s.z0[hold]
        v,r=s.solve(v,freeze=[2,hold],maxeval=100,tol=2e-12,bounds={0:(.02,.996)})
        met=s.metrics(v)
        fp.write(json.dumps(dict(i=i,amp=amp,idx=s.observable,hold=hold,det=de,P=P.tolist(),M=s.M,ss=s.ss.tolist(),
                        v=v.tolist(),cost=np.linalg.norm(r.fun),**met))+'\n');fp.flush()
        if met.get('scaled_gap',1e8)>3e-5 or np.linalg.norm(r.fun)>3e-7:break
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    rs=[z for f in sorted(glob.glob('runs/bif_*.jsonl')) for l in open(f) if 0 in (z:=json.loads(l))['brackets']]
    rng=np.random.default_rng(188399);rng.shuffle(rs)
    with open(f'runs/double_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,min(64,len(rs)),a.shards):
            try:one(i,rs[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
