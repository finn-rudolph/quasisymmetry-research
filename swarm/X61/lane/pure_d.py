"""Pure-d projected S shooting seeds by independent exact-energy periodic quadrature."""
import argparse,json,warnings
import numpy as np
from geometry_b import Geometry,prolong

def one(i,fp):
    rng=np.random.default_rng(138941+i)
    typ='regular' if i%2 else 'stops'
    d=(rng.choice([-1,1])*np.exp(rng.uniform(-3,4)) if i%3 else None)
    old=Geometry(typ,4,force='d',weight=0.,fixed_d=d)
    v=np.zeros(old.nvar)
    if typ=='regular':
        v[:2]=np.log([rng.uniform(.04,.9),rng.uniform(.22,1.2)])
        v[2:]=rng.normal(size=len(v)-2)*.35
        v[2]=rng.uniform(.65,1.6)
    else:
        v[0]=np.log(rng.uniform(.15,6.));v[1]=rng.uniform(-.55,.55)
        v[2:]=rng.normal(size=len(v)-2)*.32
    fix=[0] if i%4<2 else []
    if typ=='regular' and i%4==0:fix.append(2)
    if i%6==2:fix.append(1)
    for N in [4,8,14]:
        ins=Geometry(typ,N,force='d',weight=0.,fixed_d=d)
        if N!=old.N:v=prolong(v,old,ins)
        v,r=ins.solve(v,freeze=fix,maxeval=180)
        check=Geometry(typ,N,512,force='d',weight=0.,fixed_d=d).calc(v,True)
        fp.write(json.dumps(dict(i=i,typ=typ,N=N,fix=fix,d_fixed=d,v=v.tolist(),
                  cost=np.linalg.norm(r.fun),nfev=r.nfev,**check))+'\n');fp.flush()
        old=ins
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    with open(f'runs/pured_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,72,a.shards):
            try:one(i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
