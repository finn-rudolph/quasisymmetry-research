# Last updated 2026-11-26 23:47 by X47
"""Normalize the sign involution and inspect the fibre supports over z."""
import sys,pickle
from structure import polynomials
from flint import fmpq_mpoly_ctx
from functools import reduce
from itertools import product

def scale(ps):
    ctx=fmpq_mpoly_ctx.get(('t','u','v','z'),ordering='degrevlex')
    result=[]
    for f in ps:
        terms=list(f.terms())
        mon=[(int(m[0]-m[1]-m[2]),int(m[1]),int(m[2]),int(m[3])) for m,c in terms]
        off=min(m[0] for m in mon)
        assert all((m[0]-off)%2==0 for m in mon),(off,sorted({m[0] for m in mon}))
        d={((i-off)//2,j,k,l):c for (i,j,k,l),(_,c) in zip(mon,terms)}
        result.append(ctx.from_dict(d))
    return ctx,result

if __name__=='__main__':
    _,_,ps=polynomials(sys.argv[1])
    for w in product(range(2),repeat=3):
        print(w,[sorted({sum(int(a)*b for a,b in zip(m,w))%2 for m in f.monoms()}) for f in ps[:3]])
    ctx,qs=scale(ps)
    for f in qs:
        support={tuple(int(i) for i in m[:3]) for m in f.monoms()}
        print(f.degrees(),sum(max(m[i] for m in support) for i in range(3)),len(support),max(sum(m) for m in support),flush=True)
