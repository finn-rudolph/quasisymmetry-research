"""Fast exact mod-p linear algebra using the orchestrator-provided python-flint.

No installation is performed by X4. API matches the M14 helpers where used.
"""
import os
import numpy as np
from flint import nmod_mat

P=int(os.environ.get('M8_PRIME','67108859'))

def mat(A):
    return nmod_mat(A.shape[0],A.shape[1],(A%P).ravel().tolist(),P)

def array(A):
    return np.array(A.tolist(),dtype=np.int64).reshape(A.nrows(),A.ncols())

def rref(A):
    R,r=mat(A).rref()
    out=array(R)
    piv=[int(np.flatnonzero(out[i])[0]) for i in range(r)]
    return r,piv,out

def rank(A):
    if 0 in A.shape:return 0
    return mat(A).rank()

def kernel(A):
    if A.shape[0]==0:return np.eye(A.shape[1],dtype=np.int64)
    R,r=mat(A).nullspace()
    return array(R)[:,:r]

def solve_many(A,B):
    """Particular solution on independent rows; residual is an exact cokernel map."""
    rr,cp,_=rref(A)
    rt,rp,_=rref(A.T)
    assert rr==rt
    if rr==0:return np.zeros((A.shape[1],B.shape[1]),dtype=np.int64),B%P,0
    core=mat(A[np.ix_(rp,cp)])
    sol=core.solve(mat(B[rp]))
    X=np.zeros((A.shape[1],B.shape[1]),dtype=np.int64)
    X[cp]=array(sol)
    residual=array(mat(B)-mat(A[:,cp])*sol)
    assert not np.any(residual[rp])
    return X,residual,rr

def solve_affine(A,b,rng,particular_only=False):
    X,R,r=solve_many(A,b[:,None])
    if np.any(R):return None,r,None
    x=X[:,0]
    if not particular_only:
        K=kernel(A)
        coef=rng.integers(0,P,size=K.shape[1],dtype=np.int64)
        for at in range(0,K.shape[1],256):
            x=(x+K[:,at:at+256]@coef[at:at+256])%P
    return x,r,A.shape[1]-r
