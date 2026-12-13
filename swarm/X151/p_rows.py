"""Additional rows of bounded degree on the angular endpoint."""
from angular_cert import *
from top_inf import load as cache
from pole7 import signed
from n_end import liftN,coeff,End,defaultdict
from end_fast import Fast
from flint import fmpq_mpoly
def raw():
    r,F=cache(3)
    return signed(r,{k:F[t] for k,t in zip('NAB',['C43','C42','Q4'])})
def inspect(r,F):
    q=End('u')
    q.extend()
    for name,f in F.items():
        degree={'N':5,'A':6,'B':8}[name]
        tab=coeff(r,f,degree)
        h=defaultdict(int)
        for (r0,s,e,L,vs),poly in tab.items():
            h[(e+2-2*s-2*L,e+2-2*s,L)]+=len(poly)
        print(name,len(tab),'data',[(p,h[p]) for p in sorted(h) if p[0]<=2 or p[1]<0],flush=True)
        if min(t[0] for t in h)>=0 and min(t[1] for t in h)>=0:
            T=liftN(q,r,f,degree)
            print(name,len(T),flush=True)
if __name__=='__main__':inspect(*raw())
