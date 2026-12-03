"""Test for a Hessian-only exceptional polynomial by a sparse exact Macaulay maximal minor.

Rows are weight-bounded monomial multiples of the ten universal equations.
Columns are the union of support of those rows before specializing any Hessian
data. Full column rank mod p proves a nonzero Q[ell,t,g] minor; since column
one occurs, generic Hessian data would then have an empty fibre.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import sys
from flint import nmod_mat
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import structural_rank
ap=argparse.ArgumentParser()
ap.add_argument('--sector',choices=['jordan','centered','real'],default='jordan')
ap.add_argument('--n',type=int,default=9);ap.add_argument('--prime',type=int,default=40009)
ap.add_argument('--max',type=int,default=12)
ap.add_argument('--weights',default='1,1,2')
opts=ap.parse_args()
if opts.sector=='centered':
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'modes'))
    from tilted_shear import universal
elif opts.sector=='real':
    from real_round import universal as real_universal,primitive
    def universal(n,p,report):
        c,rr=real_universal(n,p)
        return c,primitive(c,rr)
else:
    from tilted_jordan import universal
print('sector',opts.sector,flush=True)
_,eqs=universal(opts.n,0,lambda *v:None)
p=opts.prime
w=tuple(map(int,opts.weights.split(',')))
assert len(w)==3 and min(w)>0
def wt(e):return sum(int(ee)*ww for ee,ww in zip(e,w))
polys=[]
for m,j,f in eqs:
    d=defaultdict(int)
    for ex,co in f.terms():
        if opts.sector=='real':
            h,v,s,tt,ee=ex
            factor=pow(2,int(tt),p)*pow(4,int(ee),p)
        else:
            ell,h,v,s,t,g=ex
            factor=pow(3,int(ell),p)*pow(4,int(g),p)
        num=int(co.p)*pow(int(co.q),-1,p)*factor%p
        mon=tuple(map(int,(h,v,s)))
        d[mon]=(d[mon]+num)%p
    polys.append((max(map(wt,d)),dict(d)))
for D in range(max(deg for deg,d in polys),opts.max+1):
    rows=[];cols=set()
    for deg,f in polys:
        B=D-deg
        for i in range(B//w[0]+1):
            for j in range((B-i*w[0])//w[1]+1):
                for k in range((B-i*w[0]-j*w[1])//w[2]+1):
                    row={(h+i,v+j,s+k):v0 for (h,v,s),v0 in f.items()}
                    cols.update(row)
                    rows.append(row)
    cols=sorted(cols)
    assert (0,0,0) in cols
    M=nmod_mat([[row.get(cc,0) for cc in cols] for row in rows],p)
    r=M.rank()
    ci={c:i for i,c in enumerate(cols)}
    ii,jj=zip(*[(i,ci[c]) for i,row in enumerate(rows) for c in row]+[(len(rows),ci[(0,0,0)])])
    support=csr_matrix(([1]*len(ii),(ii,jj)),shape=(len(rows)+1,len(cols)))
    upper=int(structural_rank(support))
    print('D',D,'rows',len(rows),'structural columns',len(cols),'modular rank',r,'augmented structural rank upper bound',upper,flush=True)
    if r==upper:
        print('PASS: unit over generic Hessian parameters by a nonzero modular rank minor and a universal matching upper bound.',flush=True)
        break
else:
    print('NO ANSWER: missing full column rank through stated weight degree.',flush=True);raise SystemExit(3)
