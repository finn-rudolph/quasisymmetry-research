"""Sparse weighted Macaulay evaluation on a chosen coordinate projection."""

from itertools import product
from mixed_reduced import universal
from flint import nmod_mat
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import structural_rank
import argparse

par=argparse.ArgumentParser()
par.add_argument("chart",choices=["axial","skew"])
par.add_argument("--n",type=int,default=9)
par.add_argument("--p",type=int,default=40009)
par.add_argument("--parameter",default="g")
par.add_argument("--weights",default="")
par.add_argument("--max",type=int,default=23)
par.add_argument("--min",type=int,default=6)
par.add_argument("--max-cols",type=int,default=550)
op=par.parse_args()
names,rows,guard=universal(op.chart,op.n,0)
idx=names.index(op.parameter)
p=op.p
weights=list(map(int,op.weights.split(","))) if op.weights else [1]*(len(names)-1)
assert len(weights)==len(names)-1
def wt(e): return sum(i*j for i,j in zip(e,weights))
polys=[]
for m,k,j,f in rows:
    co={}
    for ex,v in f.terms():
        e=list(map(int,ex));pow0=e.pop(idx);key=tuple(e)
        z=int(v.p)*pow(int(v.q),-1,p)*pow(3,pow0,p)
        co[key]=(co.get(key,0)+z)%p
    print(m,k,j,f.degrees(),"fibre",max(map(wt,co)),flush=True)
    polys.append(co)
for D in range(op.min,op.max+1):
    R=[];columns=set()
    for f in polys:
        deg=max(map(wt,f))
        if deg>D: continue
        for mul in product(*(range(1+(D-deg)//w) for w in weights)):
            if wt(mul)>D-deg: continue
            row={tuple(i+j for i,j in zip(mul,e)):v for e,v in f.items()}
            columns.update(row);R.append(row)
    if not R: continue
    cols=sorted(columns)
    assert cols[0]==(0,)*len(weights)
    if len(cols)>op.max_cols: print("cap",len(cols),flush=True);break
    M=nmod_mat([[r.get(c,0) for c in cols] for r in R],p)
    rank=M.rank()
    ci={c:i for i,c in enumerate(cols)}
    ii,jj=zip(*[(i,ci[c]) for i,r in enumerate(R) for c in r]+[(len(R),0)])
    upper=int(structural_rank(csr_matrix(([1]*len(ii),(ii,jj)),shape=(len(R)+1,len(cols)))))
    print("M",D,len(R),len(cols),rank,upper,flush=True)
    if rank==upper:
        print("PASS generic projected interval Q",op.parameter,flush=True);break
