"""Closed spatial trials with identity monodromy in one circuit about the cylinder."""
import argparse,json,warnings
import numpy as np
from closed_shapes import Closed,longer

def one(case,i,fp):
    rng=np.random.default_rng((701231 if case=='A' else 188790)+i)
    target=[.15,.30,.60][i%3]
    old=Closed(case,1.,3,identity_contrast=target)
    groups=2 if case=='A' else 4
    v=np.r_[rng.normal(size=3*groups)*.25/np.tile(np.arange(1,4)**2,groups),
            rng.uniform(-.65,.65,2) if case=='A' else []]
    v[old.ncoef+1]=rng.uniform(.07,.28)*rng.choice([-1,1])
    if case=='B':v[old.N]=0.
    for N in [3,6,10]:
        ins=Closed(case,1.,N,identity_contrast=target)
        if N!=old.N:v=longer(v,old,ins)
        if N==3:weights=np.clip(ins.calc(v,True)['raw'],[.25,.4,.4,.6],[3.,5.,8.,10.])
        ins.weights=weights
        v,r=ins.solve(v,([N] if case=='B' else []),85)
        fine=Closed(case,1.,N,384,identity_contrast=target);fine.weights=weights
        fp.write(json.dumps(dict(i=i,N=N,target=target,nfev=r.nfev,v=v.tolist(),
                                 cost=np.linalg.norm(r.fun),**fine.calc(v,True)))+'\n');fp.flush()
        old=ins

def main():
    a=argparse.ArgumentParser();a.add_argument('case',choices=['A','B'])
    a.add_argument('shard',type=int);a.add_argument('shards',type=int);a=a.parse_args()
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    with open(f'runs/identity_{a.case}_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,12,a.shards):
            try:one(a.case,i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
if __name__=='__main__':main()
