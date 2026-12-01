"""Additional shooting on the g=0 stratum of B and from helical starts."""
import argparse
import json
from pathlib import Path
import numpy as np
from shooting import Shoot,b_seed
from survey import report

def run(i,fp):
    rng=np.random.default_rng(i+200124)
    M=14;typ=i%5
    amp=rng.uniform(.18,.95);uc=np.exp(amp)*rng.uniform(.33,1.55)
    seed=b_seed(M,uc,amp,uc*amp*rng.uniform(.6,2.1),
                rng.uniform(-.32,.32,3))
    z,p,h=seed
    if typ==0:
        # Exact E=1 helix, with its linear m retained at every shooting node.
        y=float(z[0,3])*rng.choice([-1,1]);w=4*(1-y*y)
        z[:]=[w,0,0,y,(2*y*y+w/4)*y,0]
        z[:,1]=2*y*h*np.arange(M)/(M*w)
        p[:]=0
    if typ==1:
        # An independently perturbed polygon. Do not enforce reversal.
        z[1:,2:4]+=rng.normal(size=(M-1,2))*.1
        rr=(z[:,2:4]**2).sum(axis=1)
        z[:,2:4]/=np.maximum(1,np.sqrt(rr)/.98)[:,None]
        z[:,0]=4*(1-(z[:,2:4]**2).sum(axis=1))
        z[1:,4:]+=rng.normal(size=(M-1,2))*.16*np.maximum(.2,np.std(z[:,4:],axis=0))
    if typ in [1,2,3]:
        p[2]=0.
        if abs(p[1])<.05:p[1]=rng.choice([-1,1])*rng.uniform(.1,2)
    if typ==4:p[1:]*=.3
    s=Shoot('B',(z,p,h),steps=32)
    if typ in [1,2]:fix=[0,3]
    elif typ==3:fix=[2,3]
    elif typ==0:fix=[0,1]
    else:fix=[0,2]
    v,r=s.solve(freeze=fix,maxeval=150)
    if max(abs(r.fun))<1e-6:
        s.steps=96;v,r=s.solve(v,freeze=fix,maxeval=50)
    met=report(fp,'B-target',i,s,v,r,True,[typ,fix,float(p[1])])
    if typ!=0:
        s.weight=.2
        fres=[3] if typ in [1,2,3] else []
        if typ==3:fres.append(2)
        if typ==2:fres.append(0)
        bounds={0:(.1,.996),1:(np.log(.25),np.log(16))}
        if not .1<v[0]<.996 or not .25<np.exp(v[1])<16:return
        v,r=s.solve(v,freeze=fres,bounds=bounds,maxeval=130)
        report(fp,'B-target-full',i,s,v,r,True,[typ,fres])

if __name__=='__main__':
    import warnings
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    args=ap.parse_args()
    with open(f'runs/target_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,180,args.shards):
            try:run(i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:
                fp.write(json.dumps(dict(idx=i,error=str(e)))+'\n')
