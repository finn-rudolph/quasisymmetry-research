"""Check the H23 scalar in the product chart at exact guard witnesses on and off V(G)."""
from random import Random
from line_ideal import make
from proj6_audit import WITNESSES
from proj6_modular import PROFILE
from fibre_ideal import rt
from flint import nmod_mpoly_ctx
from torus_level6 import balance

for p,point,upper in WITNESSES:
    rt.set_prime(p)
    t,c,d,a,u,v,J=point
    e=rt.IU*J*pow(c*d,-1,p)%p
    make(p,'product',79231,False,False,PROFILE,(t,c,d),need_h5=True,h5_audit_points=[(a,u,v,e,c)])
p=65537
rng=Random(78361)
low=tuple(rng.randrange(1,65000) for _ in range(7));anchor=tuple(rng.randrange(1,65000) for _ in range(3))
_,eq,g,pos=make(p,'product',79231,False,False,low,anchor,audit=True,need_h5=True)
f=eq['Dh5']
print('product Dh5',len(f),'total degree',f.total_degree(),'degrees',f.degrees(),flush=True)
S=anchor[1]*anchor[2]%p
ctx=nmod_mpoly_ctx.get(('a','c','d','u','v','e'),modulus=p)
balanced,shift=balance(f,ctx,p,S)
for cc in (3,17):
    point=(37,cc,S*pow(cc,-1,p)%p,43,47,53)
    assert int(balanced(*point))*pow(cc,shift,p)%p==int(f(37,43,47,53,cc))
print('balanced product Dh5',len(balanced),'degree',balanced.total_degree(),'degrees',balanced.degrees(),'shift',shift,flush=True)
