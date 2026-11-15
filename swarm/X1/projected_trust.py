"""Euclidean trust-region least-squares step via a positive ridge multiplier.

Numerical search aid. Solves min ||A z+r|| subject to ||z||_2 <= radius;
the returned multiplier and KKT residual can be independently checked.
"""
from decimal import Decimal
import numpy as np
from flint import arb,arb_mat,ctx
from projected_jacobian import minimum_norm_step

def trust_step(A,r,radius,digits,unconstrained=None):
    ctx.dps=digits+30
    if unconstrained is None:unconstrained,_=minimum_norm_step(A,r,digits)
    def norm(v):return sum(a*a for a in v).sqrt()
    if norm(unconstrained)<=radius:return unconstrained,dict(multiplier='0',step_norm=str(norm(unconstrained)),boundary=False)
    aq=arb_mat([[arb(str(v)) for v in row] for row in A]);at=aq.transpose();G=aq*at
    rhs=arb_mat([[arb(str(-v))] for v in r]);m=len(r)
    def evaluate(lam):
        M=arb_mat([[G[i,j]+(arb(str(lam)) if i==j else 0) for j in range(m)] for i in range(m)])
        z=at*M.solve(rhs)
        v=np.array([Decimal(z[i,0].mid().str(digits+5,radius=False,more=True)) for i in range(A.shape[1])],dtype=object)
        return v,norm(v)
    hi=max(Decimal(1),max(sum(v*v for v in row) for row in A))*Decimal('1e-12')
    z,n=evaluate(hi)
    for _ in range(100):
        if n<=radius:break
        hi*=10;z,n=evaluate(hi)
    else:raise ArithmeticError('could not bracket trust multiplier above')
    lo=Decimal(0)
    for _ in range(100):
        test=hi/10;v,nv=evaluate(test)
        if nv>radius:lo=test;break
        hi=test;z,n=v,nv
    else:raise ArithmeticError('could not bracket trust multiplier below')
    for _ in range(40):
        mid=(lo*hi).sqrt();v,nv=evaluate(mid)
        if nv>radius:lo=mid
        else:hi=mid;z,n=v,nv
        if abs(n-radius)<=radius*Decimal('1e-8'):break
    return z,dict(multiplier=str(hi),step_norm=str(n),boundary=True)
