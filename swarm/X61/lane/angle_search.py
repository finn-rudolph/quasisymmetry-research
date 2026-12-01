"""Rotate the CENTERED B forcing toward the pure-d stratum by period-map continuation."""
import argparse,glob,json,warnings
import numpy as np
from shooting import Shoot,circle_seed
from switch import features

class Angle(Shoot):
    def __init__(self,seed,mode):
        super().__init__('B',seed,steps=80)
        self.mode=mode;pair,_=self.pair(self.z0,False)
        self.D0=np.linalg.norm(pair);self.theta0=np.arctan2(pair[1],pair[0]);self.theta=self.theta0
    def pair(self,v,jac):
        z,p,h=self.unpack(v);w,m=z[:,:2].T
        den=w.sum();bar=np.sum(w*m)/den
        rho2=np.sum(w*(m-bar)**2+1/w)/den;rho=np.sqrt(rho2)
        G=np.array([p[1]+p[2]*bar,p[2]*rho])
        if not jac:return G,None
        am=np.stack([w/den,w*(m-bar)/(rho*den)])
        aw=np.stack([(m-bar)/den,((m-bar)**2-1/w**2-rho2)/(2*rho*den)])
        J=np.zeros((2,len(v)))
        J[:,0]=aw[:,0]*(-8*v[0])
        inside=v[self.gdim:].reshape(-1,5)
        J[:,self.gdim::5]=am[:,1:]
        for j in [1,2]:
            J[:,self.gdim+j::5]=aw[:,1:] * (-inside[:,j]*w[1:]**2/2)
        J*=p[2];J[0,2]=1;J[:,3]=[bar,rho]
        return G,J
    def pieces(self,v,need_jac):
        rr=super().pieces(v,need_jac);G,J=self.pair(v,need_jac)
        t=np.array([np.cos(self.theta),np.sin(self.theta)])
        if self.mode=='size':
            ext=J/self.D0 if need_jac else G/self.D0-t
        else:
            n=np.array([-t[1],t[0]])
            ext=n[None,:]@J/self.D0 if need_jac else np.array([n@G/self.D0])
        return np.concatenate((rr,ext),axis=0)

def starts():
    return [r for f in sorted(glob.glob('runs/asymsearch_*.jsonl')) for l in open(f)
            if (r:=json.loads(l)).get('mode')=='phase' and r.get('scaled_gap',1e6)<2e-6 and r['relative_d']>.001]
def one(i,row,fp):
    dummy=Shoot('B',circle_seed(.5,1.,row['M']))
    seed=dummy.unpack(np.array(row['v']))
    for mode in ['size','period','torsion']:
        s=Angle(seed,mode);v=s.z0.copy()
        fix=[] if mode=='size' else ([1] if mode=='period' else [0])
        end=0. if np.cos(s.theta)>0 else np.copysign(np.pi,s.theta)
        target=end-s.theta0;fraction=0.;step=.014
        for j in range(42):
            trial=min(1.,fraction+step)
            s.theta=s.theta0+trial*target
            vv,r=s.solve(v,freeze=fix,maxeval=85,tol=2e-12)
            met=s.metrics(vv,nout=12,refine=6);extra=features(s,vv)
            ok=met.get('scaled_gap',1e9)<3e-6 and np.linalg.norm(r.fun)<2e-7
            fp.write(json.dumps(dict(i=i,source=row['i'],mode=mode,fraction=trial,accepted=bool(ok),
                D0=s.D0,theta0=s.theta0,theta=s.theta,M=s.M,v=vv.tolist(),cost=np.linalg.norm(r.fun),
                **extra,**met))+'\n');fp.flush()
            if ok:
                fraction=trial;v=vv;step=min(.16,step*1.5)
                if trial==1:break
            else:
                step*=.4
                if step<.0015:break
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning);rows=starts()
    with open(f'runs/angle_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rows),a.shards):
            try:one(i,rows[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
