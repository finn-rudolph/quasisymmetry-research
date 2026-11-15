"""Consistent and inconsistent linear checks for the separable search step."""
from decimal import Decimal,getcontext
import numpy as np
from flint import arb,arb_mat
from separable_step import separable_step
getcontext().prec=140
rng=np.random.default_rng(173)
for deficient in (False,True):
    base=rng.integers(-3,4,(6,10))
    raw=np.vstack([base,base[0]+2*base[1]]) if deficient else base
    A=np.array([[Decimal(int(v)) for v in row] for row in raw],dtype=object)
    b=np.array([Decimal(int(v)) for v in rng.integers(-3,4,len(raw))],dtype=object)
    z,info=separable_step(A,b,[7,8,9],140);res=A@z+b
    assert max(abs(v) for v in A.T@res)<Decimal('1e-120')
    if not deficient:
        assert max(abs(v) for v in res)<Decimal('1e-120')
        aa=arb_mat([[arb(str(v)) for v in row] for row in A]);at=aa.transpose()
        full=at*(aa*at).solve(arb_mat([[arb(str(-v))] for v in b]))
        baseline=sum(Decimal(full[j,0].mid().str(145,radius=False,more=True))**2 for j in range(7))
        assert sum(z[j]**2 for j in range(7))<=baseline+Decimal('1e-120')
    print('SEPARABLE STEP PASS',dict(rank_deficient=deficient,**info,normal_defect=str(max(abs(v) for v in A.T@res))),flush=True)
