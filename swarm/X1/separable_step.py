"""Numerical Newton step for a separable affine/nonlinear residual map.

Eliminate the affine columns before minimizing the norm of the lower-data
step. Unlike a full minimum-norm step this puts no artificial cost on the
affine variables, which will be refitted at each trial. Search aid only.
"""
from decimal import Decimal
import numpy as np
from flint import arb,arb_mat,ctx
from decimal_linear import solve

def separable_step(A,b,affine_positions,digits):
    ctx.dps=digits+30
    def dec(v):return Decimal(v.mid().str(digits+5,radius=False,more=True))
    def matrix(a):return arb_mat([[arb(str(v)) for v in row] for row in a])
    def array(a):return np.array([[dec(a[i,j]) for j in range(a.ncols())] for i in range(a.nrows())],dtype=object)
    yp=list(affine_positions);lp=[j for j in range(A.shape[1]) if j not in set(yp)]
    _,yrank,ypiv=solve(A[:,yp],-b,return_pivots=True,threshold=Decimal('1e-40'))
    assert yrank>0 and lp
    ysel=[yp[j] for j in ypiv];Y=matrix(A[:,ysel]);L=matrix(A[:,lp]);rhs=matrix([[-v] for v in b])
    Yt=Y.transpose();Z=(Yt*Y).solve(Yt)
    B=L-Y*(Z*L);q=rhs-Y*(Z*rhs);bd=array(B)
    _,rank,pc=solve(bd,np.full(len(bd),Decimal(0),dtype=object),return_pivots=True,threshold=Decimal('1e-40'))
    if rank:
        _,rr,pr=solve(bd.T,np.full(len(lp),Decimal(0),dtype=object),return_pivots=True,threshold=Decimal('1e-40'))
        assert rr==rank
        U=arb_mat([[B[i,j] for j in pc] for i in range(B.nrows())])
        H=arb_mat([[B[i,j] for j in pc] for i in pr])
        V=H.solve(arb_mat([[B[i,j] for j in range(B.ncols())] for i in pr]))
        Ut=U.transpose();w=(Ut*U).solve(Ut*q);Vt=V.transpose()
        lower=Vt*(V*Vt).solve(w)
    else:lower=arb_mat([[0] for j in lp])
    affine=Z*(rhs-L*lower)
    result=np.full(A.shape[1],Decimal(0),dtype=object)
    result[lp]=[dec(lower[i,0]) for i in range(len(lp))]
    result[ysel]=[dec(affine[i,0]) for i in range(len(ysel))]
    return result,dict(affine_rank=yrank,reduced_rank=rank)
