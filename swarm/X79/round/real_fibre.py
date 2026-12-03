"""Sparse Macaulay fibre for the round nonzero real exponent, including boundary nullvectors."""
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
from flint import fmpq_mpoly_ctx,nmod_mat
from real_round import universal,primitive

def make(n,d,weights):
    _,raw=universal(n,0)
    ctx=raw[0][-1].context()
    eq=primitive(ctx,raw)
    shp=fmpq_mpoly_ctx.get(('s','E'))
    rows=[];cols=set()
    def w(m):return sum(a*b for a,b in zip(m,weights))
    for m,j,ff in eq:
        grouped=defaultdict(dict)
        for (h,v,k,s,e),c in ff.terms():grouped[(h,v,k)][(s,e)]=c
        groups={ex:shp.from_dict(vals) for ex,vals in grouped.items()}
        budget=d-max(map(w,groups))
        for sh in product(*(range(budget//i+1) for i in weights)):
            if w(sh)>budget:continue
            row={tuple(a+b for a,b in zip(ex,sh)):c for ex,c in groups.items()}
            rows.append(row);cols.update(row)
    return shp,rows,sorted(cols)

def evalp(f,s,e,p):
    z=f(s,e)
    return int(z.p)*pow(int(z.q),-1,p)%p

def run(n,d,weights,p):
    shp,rows,cols=make(n,d,weights)
    mask=[{c:evalp(f,2,4,p) for c,f in r.items()} for r in rows]
    a=nmod_mat([[r.get(c,0) for c in cols] for r in mask],p)
    one={cols.index((0,0,0))}
    aug=nmod_mat([*a.tolist(),[int(i in one) for i in range(len(cols))]],p)
    z,defect=a.nullspace()
    support=[i for i in range(len(cols)) if any(z[i,j] for j in range(defect))]
    print('degree',d,'size',len(rows),len(cols),'rank',a.rank(),'aug rank',aug.rank(),'defect',defect,flush=True)
    print('kernel coordinate indices',support,'monomials',[cols[i] for i in support],flush=True)
    for j in range(defect):
        print('support',j,[cols[i] for i in support if z[i,j]],flush=True)
    cuse=[cols[i] for i in support]
    rr=[[r.get(c) for c in cuse] for r in rows if any(c in r for c in cuse)]
    print('restricted matrix',len(rr),len(cuse),'target rank',len(cuse)-defect,flush=True)
    assert all(0!=sum(c) for c in cuse)
    exact=[[val if val is not None else shp.constant(0) for val in r] for r in rr]
    prev=shp.constant(1)
    rank=0
    while exact and exact[0]:
        piv=min(((len(v),int(v.total_degree()),i,j) for i,r in enumerate(exact)
                 for j,v in enumerate(r) if v),default=None)
        if piv is None:break
        _,_,i,j=piv
        exact[0],exact[i]=exact[i],exact[0]
        for r in exact:r[0],r[j]=r[j],r[0]
        h=exact[0];cur=h[0]
        nxt=[]
        for r in exact[1:]:
            row=[]
            for cc in range(1,len(h)):
                num=cur*r[cc]-r[0]*h[cc]
                q,rem=divmod(num,prev);assert not rem
                row.append(q)
            nxt.append(row)
        exact=nxt;prev=cur;rank+=1
    print('exact universal restricted rank',rank,flush=True)
    assert rank==len(cuse)-defect
    print('PASS: generic (s,E) excludes every lower profile and mode triple.',flush=True)
    return shp,rows,cols,rr,defect

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=9);ap.add_argument('--d',type=int,default=8)
    ap.add_argument('--weights',default='1,1,2');opts=ap.parse_args()
    run(opts.n,opts.d,list(map(int,opts.weights.split(','))),40009)
