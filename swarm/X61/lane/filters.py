"""Solve periodic return plus a square number of pointwise real compatibility tests.
The rest of the trajectory is held out from these tests.
"""
import argparse,glob,json,warnings
import numpy as np
from shooting import Shoot,Kval,circle_seed,flow
from survey import report

class Filter(Shoot):
    def __init__(self,case,seed,grid,which,**kw):
        self.family=case
        super().__init__('A' if case=='Bs' else case,seed,real_weight=1.,**kw)
        self.filter=np.zeros((len(grid),self.M))
        self.grid=grid
        for j,pos in enumerate(grid):
            self.filter[j,pos]=1;self.filter[j,which]-=1
    def observation(self,z,par):
        if self.family=='Bs':return Kval(z,par)
        return super().observation(z,par)
    def pieces(self,v,need_jac):
        rr=super().pieces(v,need_jac)
        return np.concatenate((rr[:-self.M],self.filter@rr[-self.M:]),axis=0)
def restore(row,case):
    # Only unpacking depends on the number of nodes; the dummy seed is discarded.
    dummy=circle_seed(.5,1.,row['M'])
    s=Shoot('A' if case=='Bs' else case,dummy)
    return s.unpack(np.array(row['v']))
def refined(seed):
    z,p,h=seed
    out,ok=flow(z,p,h/len(z),32,2)
    if not all(ok):raise ValueError('refinement failed')
    return np.stack((z,out[:,0]),axis=1).reshape(-1,6),p,h
def pool(case):
    fs=(['ac_*','ar_*'] if case=='A' else (['ac_*'] if case=='Bs' else ['br_*']))
    rows=[json.loads(l) for patt in fs for f in sorted(glob.glob('runs/'+patt+'.jsonl')) for l in open(f)]
    rows=[r for r in rows if r.get('scaled_gap',1e20)<2e-6 and r.get('Rmin',0)>1e-4
          and (case!='Bs' or abs(r['par'][0])<1e-12)]
    rng=np.random.default_rng(7546);rng.shuffle(rows)
    return rows

def one(i,case,rows,fp):
    row=rows[i%len(rows)]
    seed=refined(restore(row,case)); M=len(seed[0])
    n=3 if case=='A' else 2
    which=0 if case!='B' or i%3==0 else M//8
    # In B a symmetric orbit has K=0 at sectional phases 0 and 1/2.
    # Avoid such forced zeros and avoid equivalent points on opposite half-arcs.
    if case=='B':grid=([M//8,M//3] if which==0 else [M//4,5*M//12])
    elif case=='Bs':grid=[M//3,2*M//3]
    else:grid=[[M//4,M//2,3*M//4],[M//6,M//3,2*M//3],[M//5,M//2,4*M//5]][i%3]
    s=Filter(case,seed,grid,which,steps=40)
    bounds={0:(.10,1.8 if case!='B' else .992),1:(np.log(.35),np.log(18))}
    v=s.z0.copy()
    if not (bounds[0][0]<v[0]<bounds[0][1] and bounds[1][0]<v[1]<bounds[1][1]):return
    fix=[2] if case=='Bs' else []
    v,r=s.solve(v,freeze=fix,bounds=bounds,maxeval=180,tol=1e-11)
    if max(abs(r.fun))<1e-5:
        s.steps=112
        v,r=s.solve(v,freeze=fix,bounds=bounds,maxeval=80,tol=2e-13)
    met=report(fp,'filter-'+case,i,s,v,r,True,[row['kind'],row['idx'],row['tag'],which,grid])
if __name__=='__main__':
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser();ap.add_argument('case',choices=['A','B','Bs'])
    ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    ap.add_argument('--count',type=int,default=110);args=ap.parse_args()
    rows=pool(args.case)
    with open(f'runs/filter_{args.case}_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,min(len(rows),args.count),args.shards):
            try:one(i,args.case,rows,fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(idx=i,error=str(e)))+'\n')
