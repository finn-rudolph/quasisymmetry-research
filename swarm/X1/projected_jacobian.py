"""Exact variable-projection Jacobian formula; numerical search aid only.

All row and coordinate scales are fixed while taking each derivative.
Joint affinity makes an affine-coordinate difference of lower Jacobians
an exact mixed derivative, up to the chosen arithmetic's rounding.
"""
from decimal import Decimal
import numpy as np
from flint import arb,arb_mat,ctx
from decimal_linear import solve

def minimum_norm_step(A,r,digits,threshold=Decimal('1e-40')):
    """Minimum Euclidean norm among least-squares solutions of A z=-r."""
    ctx.dps=digits+30
    _,rank,pc=solve(A,np.full(A.shape[0],Decimal(0),dtype=object),return_pivots=True,threshold=threshold)
    if not rank:return np.full(A.shape[1],Decimal(0),dtype=object),0
    _,rr,pr=solve(A.T,np.full(A.shape[1],Decimal(0),dtype=object),return_pivots=True,threshold=threshold)
    assert rr==rank
    def mat(v):return arb_mat([[arb(str(a)) for a in row] for row in v])
    U=mat(A[:,pc]);H=mat(A[np.ix_(pr,pc)]);V=H.solve(mat(A[pr,:]));Ut=U.transpose();Vt=V.transpose()
    q=(Ut*U).solve(Ut*mat([[-v] for v in r]));z=Vt*(V*Vt).solve(q)
    return np.array([Decimal(z[j,0].mid().str(digits+5,radius=False,more=True)) for j in range(A.shape[1])],dtype=object),rank

def projected_matrix(A,r,affine_positions,mixed,digits):
    """A is scaled full J; mixed[j,l] = r^T dY_j/dl in those scales."""
    ctx.dps=digits+30
    yp=list(affine_positions);lp=[j for j in range(A.shape[1]) if j not in set(yp)]
    def mat(v):return arb_mat([[arb(str(a)) for a in row] for row in v])
    Y=mat(A[:,yp]);L=mat(A[:,lp]);Yt=Y.transpose();Z=(Yt*Y).solve(Yt)
    B=L-Y*(Z*L)-Z.transpose()*mat(mixed)
    result=np.array([[Decimal(B[i,j].mid().str(digits+5,radius=False,more=True))
        for j in range(B.ncols())] for i in range(B.nrows())],dtype=object)
    normal=Yt*mat([[v] for v in r])
    normalmax=max(abs(Decimal(normal[i,0].mid().str(digits+5,radius=False,more=True)))
                  for i in range(normal.nrows()))
    return result,lp,dict(normal_residual=str(normalmax),affine_columns=len(yp))

def full_projected_jacobian(x,J,r,idx,weights,scales,affine_positions,jacobian,digits,progress=None):
    """jacobian(x) returns the unweighted physical J in exactly idx order."""
    yp=list(affine_positions);lp=[j for j in range(len(idx)) if j not in set(yp)]
    A=J*weights[:,None]*scales[None,:];wr=r*weights;rows=[]
    for count,j in enumerate(yp):
        shifted=x.copy();shifted[idx[j]]+=scales[j]
        Jshift=jacobian(shifted)
        # Shift by the affine scale itself: the corresponding factor cancels
        # the finite-difference denominator exactly by joint affinity.
        mixed_columns=(Jshift[:,lp]-J[:,lp])*weights[:,None]*scales[lp][None,:]
        rows.append(wr@mixed_columns)
        if progress:progress(count+1,len(yp))
    B,lp,info=projected_matrix(A,wr,yp,np.array(rows,dtype=object),digits)
    return B,lp,info
