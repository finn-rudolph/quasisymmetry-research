"""Fast native Arb products against exact rational/integer arithmetic."""
import numpy as np
from flint import arb
from arb_tower import ArbRing
from fractions import Fraction
r=ArbRing(14,100);rng=np.random.default_rng(123)
for it in range(20):
    aa=rng.integers(-10,11,(2,15));bb=rng.integers(-10,11,(2,15,3))
    a=r.vector(aa);b=r.vector(bb);c=r.mat(r.toe(a),b)
    for z in range(2):
        for k in range(15):
            for d in range(3):
                exact=sum(int(aa[z,j])*int(bb[z,k-j,d]) for j in range(k+1))
                assert c[z,k,d].is_exact() and exact in c[z,k,d]
    mm=rng.integers(-10,11,(4,6));nn=rng.integers(-10,11,(6,5));out=r.mat(r.vector(mm),r.vector(nn));want=mm@nn
    assert all(v.is_exact() and int(w) in v for v,w in zip(out.ravel(),want.ravel()))
print('PASS: native Arb polynomial convolutions and matrix products, 20 exact integer batches')
