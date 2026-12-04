"""Original cylindrical horizontal-mode equations with independent profile and cubic data."""
from fractions import Fraction as Q
from reflected_jordan import build,Local
from nonzero_jordan import direct
for ell,d,k,odd in [(Q(3,2),Q(2),Q(-1,3),False),(Q(5,2),Q(-3,2),Q(4,9),True),
                     (Q(2,3),Q(2),Q(1,4),True),(Q(1),Q(1),Q(-2),False)]:
    fixed={'ell':ell,'g':d*d}
    if not odd:fixed['k']=k
    names,rows,(W,ar,ai,zr,zi,S,V)=build(7,0,fixed,odd=odd)
    D=Local.cast(d)
    SS=[v*Local.cast(d**(1-i)) for i,v in enumerate(S)]
    VV=[v*Local.cast(d**(1-i)) for i,v in enumerate(V)]
    defects=[(m,kind,j,Local.cast(f)*D) for m,kind,j,f in rows]
    result=(W*D,[ar,ai*D,zr,zi*D],SS,VV,defects)
    direct(7,Local.cast(1),Local.cast(0),Local.cast(d*(k-ell+1)),result)
    print('original horizontal strain, divergence and GS at',ell,d,k,'odd',odd,'free symbolic',names,flush=True)
print('PASS')
