"""Substitute tilted and untilted Jordan jets back into the original cylindrical equations."""
from fractions import Fraction as Q
from aligned_axis import make,Local
from nonzero_jordan import direct

for u,w,ell,tilt in [(0,1,Q(3,2),Q(1,3)),(0,1,Q(2,3),0),
                       (Q(3,5),Q(4,5),Q(3,2),Q(-1,4)),(1,0,Q(3,2),Q(1,3))]:
    fixed=dict(u=u,w=w,ell=ell,tau=tilt,d=Q(2),s1=3,v1=2,s2=-1)
    names,rr,_,rows,fields=make(6,0,fixed)
    assert names==['v0']
    ur,wr,d,l,t=[Local.cast(rr[k]) for k in ('u','w','d','ell','tau')]
    ti=-(ur*(l-1)+2*wr*t)*d
    defects=[(m,k,j,Local(f,e)) for m,k,j,f,e in rows]
    direct(6,ur,wr,ti,(*fields,defects))
    print('full contractions, divergence and GS: ell,tau,u,w',ell,tilt,u,w,'v0 symbolic',flush=True)
print('PASS')
