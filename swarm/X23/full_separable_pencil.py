"""Exact rational stage-nine pencil for phi+z^2-R^2/2+d log R."""
from fractions import Fraction as Q
from math import comb, lcm
import sys
import numpy as np
from flint import fmpq_mat, nmod_mat, nmod_poly
sys.path.insert(0,'swarm/X12')
from rational import assemble


def qmod(q,p):
    q=Q(q)
    return q.numerator*pow(q.denominator,-1,p)%p


def pivots(M):
    rr,r=M.rref()
    return [next(j for j in range(M.ncols()) if rr[i,j]) for i in range(r)]


def build(R0=1,z0=1,L=9,audit=False):
    S,terms,linear=assemble(L)
    free=S.R.harmonic_basis()[2]
    X0=[Q(0) for _ in range(S.nunk)]; X1=X0.copy()
    for j,col in enumerate(S.cols):
        if col[0]=='chi':
            a,b,c=free[col[2]]; n=a+b
            if c==0 and n:
                fac=Q((-1)**(n+1)*comb(n,b),n*R0**n)
                if b%2==0:X1[j]=fac*(-1)**(b//2)
                else:X0[j]=fac*(-1)**((b-1)//2)
            X0[j]+= {(1,0,0):-R0,(0,0,1):2*z0,
                     (2,0,0):Q(-1,2),(0,2,0):Q(-1,2)}.get((a,b,c),0)
        else:
            k=col[2];m=S.R.mons[col[3]]
            X0[j]={(0,(0,1,0)):-1,(1,(1,0,0)):1,(1,(0,0,0)):R0}.get((k,m),0)
    A0=[[Q(0)]*S.nunk for _ in range(S.neq)]
    A1=[[Q(0)]*S.nunk for _ in range(S.neq)]
    residual=[Q(0) for _ in range(S.neq)];residual[0]=-1
    residual1=[Q(0) for _ in range(S.neq)]
    residual2=[Q(0) for _ in range(S.neq)]
    for (row,c,u),val in terms.items():
        if X0[u]: A0[row][c]+=val*X0[u]
        if X0[c]: A0[row][u]+=val*X0[c]
        if X1[u]: A1[row][c]+=val*X1[u]
        if X1[c]: A1[row][u]+=val*X1[c]
        if X0[c] and X0[u]: residual[row]+=val*X0[c]*X0[u]
        residual1[row]+=val*(X1[c]*X0[u]+X0[c]*X1[u])
        residual2[row]+=val*X1[c]*X1[u]
    for row,c,val in linear:
        A0[row][c]+=val;residual[row]+=val*X0[c]
        residual1[row]+=val*X1[c]
    assert not any(residual) and not any(residual1) and not any(residual2)
    # Integer row scaling is nonzero and independent of the parameter d.
    scales=[]
    for i in range(S.neq):
        m=lcm(*(q.denominator for q in A0[i]+A1[i]));scales.append(m)
        A0[i]=[int(q*m) for q in A0[i]]
        A1[i]=[int(q*m) for q in A1[i]]
    if audit:
        p=40009;Sp=S.__class__(L,p)
        for d0 in [0,1,7,13403]:
            X=np.array([qmod(x+d0*y,p) for x,y in zip(X0,X1)],dtype=np.int64)
            assert not np.any(Sp.residual(X))
            expected=np.array([[(a+d0*b)%p for a,b in zip(r0,r1)] for r0,r1 in zip(A0,A1)],dtype=np.int64)
            direct=Sp.jacobian(X)*np.array([v%p for v in scales],dtype=np.int64)[:,None]%p
            assert np.array_equal(expected,direct)
    return S,A0,A1,scales


def minor(A0,A1,p=40009):
    M=nmod_mat(A0,p);cols=pivots(M)
    rows=pivots(nmod_mat([[A0[i][j] for i in range(len(A0))] for j in cols],p))
    assert len(cols)==len(rows)==553
    return [[A0[i][j] for j in cols] for i in rows], [[A1[i][j] for j in cols] for i in rows],rows,cols


def interpolate_values(vals,p):
    diff=vals.copy();coefs=[]
    while diff:
        coefs.append(diff[0]);diff=[(b-a)%p for a,b in zip(diff,diff[1:])]
    poly=nmod_poly([0],p);basis=nmod_poly([1],p)
    for k,c in enumerate(coefs):
        poly+=c*basis
        basis=basis*nmod_poly([-k,1],p)*pow(k+1,-1,p)
    return poly
