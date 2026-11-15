"""Optional bounded correction for observed nonlinear model error.

This constructs an extra trial only. Actual residual descent is mandatory.
"""
from decimal import Decimal
import numpy as np
from flint import arb,arb_mat,ctx
from projected_jacobian import minimum_norm_step

def ridge_correction(A,error,multiplier,digits):
    lam=Decimal(multiplier)
    if not lam:return minimum_norm_step(A,error,digits)[0]
    assert lam>0;ctx.dps=digits+30
    aq=arb_mat([[arb(str(v)) for v in row] for row in A]);at=aq.transpose();G=aq*at
    m=len(error);M=arb_mat([[G[i,j]+(arb(str(lam)) if i==j else 0)
        for j in range(m)] for i in range(m)])
    z=at*M.solve(arb_mat([[arb(str(-v))] for v in error]))
    return np.array([Decimal(z[i,0].mid().str(digits+5,radius=False,more=True))
                     for i in range(A.shape[1])],dtype=object)

def corrected_trial(A,z,error,multiplier,radius,digits):
    correction=ridge_correction(A,error,multiplier,digits)
    def norm(v):return sum(a*a for a in v).sqrt()
    nz=norm(z);nc=norm(correction)
    info=dict(correction_norm=str(nc),velocity_norm=str(nz))
    if nc>Decimal('.5')*nz:return None,info
    candidate=z+correction;n=norm(candidate)
    if n>radius:candidate*=radius/n
    info['step_norm']=str(norm(candidate));info['boundary']=norm(candidate)>=Decimal('.99')*radius
    return candidate,info
