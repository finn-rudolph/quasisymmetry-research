"""Compare the undifferentiated H32/H23 expression for Psi on the actual SL pencil."""
import sys
from collections import defaultdict
from math import comb
from random import Random
from line_ideal import make
from line6_reduce import originals,stats

def alternate(R,ts,i,t,a,b,raw,xi,upper,den,top,values,clean,collect,alpha,eta,Ka,Kb):
    from line6_scalar import quartic_coefficients,hrow
    ns=quartic_coefficients(R,t,a,b,values)
    h3,d3=hrow(R,ts,i,raw,xi,upper,den,top,ns,3,R.constant(1))
    h2,d2=hrow(R,ts,i,raw,xi,upper,den,top,ns,2,R.constant(1))
    large=max(d3,d2)
    result=6*i*(h3*den**(large-d3)-R.inv(t)*h2*den**(large-d2))
    return {'Hpsi':clean(result)}

def run(p):
    import random
    rng=random.Random(78361); lower,anchor=(tuple(rng.randrange(1,65000) for _ in range(n)) for n in (7,3))
    _,eq,_,_=make(p,'pencil',79231,True,False,lower,anchor,need_h5=True,alternate_quartic=alternate)
    R,base,gs,divs=originals(p)
    converted={k:R.from_dict(v.to_dict()) for k,v in eq.items()}
    # Different monomial orders may give different normalization of the same row.
    for k in ('X','L','U','V','Psi'):
        f=converted[k];g=base[k]
        assert f*g.leading_coefficient()==g*f.leading_coefficient(),k
    print('row degrees and lengths',[(k,stats(f)) for k,f in converted.items()],flush=True)
    f=converted['Hpsi']; h=converted['Psi']
    same=f*h.leading_coefficient()==h*f.leading_coefficient()
    print('same up to a nonzero scalar before reductions',same,flush=True)
    for k in ('X','L','U','V'):
        g=base[k]
        f=f%g;h=h%g
    print('remainders after X,L,U,V',stats(f),stats(h),flush=True)
    print('equal up to constant after sequential remainders',f*h.leading_coefficient()==h*f.leading_coefficient(),flush=True)

if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 65537)
