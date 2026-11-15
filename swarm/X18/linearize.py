"""Exact modular full Jacobian of M19's Cartesian one-system.

Analytic first variations; imports M19 read-only.  At primes <=65521 every
integer dot product here is below 2**63. Sparse coefficient multiplication
uses int64 throughout (no numerical rank decisions).
"""
import sys
import numpy as np
from scipy.sparse import csr_matrix
sys.path.insert(0, 'swarm/M19')
from cart import Cart


def jacobian(S, X, cleared=False):
    R, p = S.R, S.p
    assert p and p <= 65521
    f = S.fields(X)
    n, q = R.n, S.nunk
    def red(a): return np.asarray(a) % p
    def mul(a, V):
        nz = a[R.I] != 0
        M = csr_matrix((a[R.I[nz]], (R.K[nz], R.J[nz])), shape=(n,n))
        return red(M @ V)
    def der(V,k):
        W=np.zeros_like(V)
        W[R.ddst[k]]=V[R.dsrc[k]]*R.dfac[k][:,None]
        return W%p
    dp=np.zeros((n,q),dtype=np.int64)
    dB=[np.zeros((n,q),dtype=np.int64) for _ in range(3)]
    ii,mm=S._csel[('p',0)]; dp[mm,ii]=1
    for k in range(3):
        ii,mm=S._csel[('B',k)]; dB[k][mm,ii]=1
    pp=[R.zero()];pp[0][0]=1
    for k in range(1,S.L+1):pp.append(R.mul(pp[-1],f['p']))
    dC=mul(f['dC'],dp);dD=mul(f['dD'],dp)
    for name,V in [('c',dC),('d',dD)]:
        ii,kk=S._csel[(name,0)]
        for col,k in zip(ii,kk):V[:,col]=(V[:,col]+pp[k])%p
    dgp=[der(dp,k) for k in range(3)]
    dF=red(2*sum(mul(f['B'][k],dB[k]) for k in range(3)))
    dH=[]
    for k in range(3):
        a,b=(k+1)%3,(k+2)%3
        v=mul(f['C'],dB[k])+mul(f['B'][k],dC)
        v+=mul(f['B'][b],dgp[a])-mul(f['B'][a],dgp[b])
        v+=mul(f['gp'][a],dB[b])-mul(f['gp'][b],dB[a])
        dH.append(red(v))
    du=[mul(f['Fi'],red(dH[k]-mul(f['u'][k],dF))) for k in range(3)]
    dJ=[red(der(dB[(k+2)%3],(k+1)%3)-der(dB[(k+1)%3],(k+2)%3)) for k in range(3)]
    dE1=[red(dJ[k]+du[k]+mul(f['D'],dB[k])+mul(f['B'][k],dD)) for k in range(3)]
    dE2=red(sum(der(dB[k],k) for k in range(3)))
    dE3=red(sum(mul(f['gp'][k],dB[k])+mul(f['B'][k],dgp[k]) for k in range(3)))
    dQ=red(sum(mul(R.d(f['F'],k),du[k])+mul(f['u'][k],der(dF,k)) for k in range(3)))
    if cleared:
        # Differential of F*E1 and F*Q. Independent polynomial formulation
        # has these same rows at solution jets, up to triangular row units.
        dE1=[red(mul(f['F'],dE1[k])+mul(f['E1'][k],dF)) for k in range(3)]
        dQ=red(mul(f['F'],dQ)+mul(f['Q'],dF))
    A=np.zeros((S.neq,q),dtype=np.int64)
    for k in range(3):
        ii,mm=S._rsel[('E1',k)];A[ii]=dE1[k][mm]
    for name,V in [('E2',dE2),('E3',dE3),('Q',dQ)]:
        ii,mm=S._rsel[(name,0)];A[ii]=V[mm]
    return A


def directional(S,X,V):
    """Separate dual-number series evaluation of the rational equations."""
    R,p=S.R,S.p
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def neg(a):return ((-a[0])%p,(-a[1])%p)
    def sub(a,b):return add(a,neg(b))
    def mul(a,b):return (R.mul(a[0],b[0]),(R.mul(a[0],b[1])+R.mul(a[1],b[0]))%p)
    def inv(a):
        ai=R.inverse(a[0]);return ai,(-R.mul(R.mul(ai,ai),a[1]))%p
    def der(a,k):return R.d(a[0],k),R.d(a[1],k)
    def dot(a,b):
        v=(R.zero(),R.zero())
        for k in range(3):v=add(v,mul(a[k],b[k]))
        return v
    xs=S.unpack(X);vs=S.unpack(V)
    pp=(xs[0],vs[0]);B=[(xs[1][k],vs[1][k]) for k in range(3)]
    one=R.zero();one[0]=1;pw=(one,R.zero())
    C=(R.zero(),R.zero());D=(R.zero(),R.zero())
    for k in range(S.L+1):
        for idx in [2,3]:
            aa=R.zero();bb=R.zero();aa[0]=xs[idx][k];bb[0]=vs[idx][k]
            if idx==2:C=add(C,mul((aa,bb),pw))
            else:D=add(D,mul((aa,bb),pw))
        pw=mul(pw,pp)
    gp=[der(pp,k) for k in range(3)];F=dot(B,B);Fi=inv(F)
    u=[mul(add(mul(C,B[k]),sub(mul(gp[(k+1)%3],B[(k+2)%3]),mul(gp[(k+2)%3],B[(k+1)%3]))),Fi) for k in range(3)]
    J=[sub(der(B[(k+2)%3],(k+1)%3),der(B[(k+1)%3],(k+2)%3)) for k in range(3)]
    E1=[add(add(J[k],u[k]),mul(D,B[k])) for k in range(3)]
    E2=add(add(der(B[0],0),der(B[1],1)),der(B[2],2))
    E3=dot(B,gp);Q=dot(u,[der(F,k) for k in range(3)])
    out=np.zeros(S.neq,dtype=np.int64)
    for k in range(3):
        ii,mm=S._rsel[('E1',k)];out[ii]=E1[k][1][mm]
    for name,v in [('E2',E2),('E3',E3),('Q',Q)]:
        ii,mm=S._rsel[(name,0)];out[ii]=v[1][mm]
    return out
