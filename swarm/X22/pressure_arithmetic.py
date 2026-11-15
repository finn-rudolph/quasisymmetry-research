"""Independent exact-Q coefficient arithmetic for X20's polynomial equations.

Only fmpq/fmpq_mat operations occur. Cart is imported for the finite-jet
index layout, not for its floating/modular arithmetic.
"""
import sys
from fractions import Fraction
from flint import fmpq, fmpq_mat
sys.path.insert(0, 'swarm/M19')
from cart import Cart


def rat(x):
    x=Fraction(x)
    return fmpq(x.numerator,x.denominator)


class QOps:
    def __init__(self,R):
        self.R=R;self.n=R.n;self.cache={}
    def zero(self,q=1):return fmpq_mat(self.n,q)
    def const(self,c):
        a=self.zero();a[0,0]=rat(c);return a
    def mm(self,a,V):
        key=tuple(a[i,0] for i in range(self.n))
        if not any(key[1:]):return key[0]*V
        if key not in self.cache:
            M=fmpq_mat(self.n,self.n)
            for i,j,k in zip(self.R.I,self.R.J,self.R.K):
                if key[int(i)]:M[int(k),int(j)]=key[int(i)]
            self.cache[key]=M
        return self.cache[key]*V
    def d(self,V,k):
        out=self.zero(V.ncols())
        for i,j,c in zip(self.R.dsrc[k],self.R.ddst[k],self.R.dfac[k]):
            for a in range(V.ncols()):
                if V[int(i),a]:out[int(j),a]=int(c)*V[int(i),a]
        return out
    def power(self,a,exponent):
        exponent=Fraction(exponent);c=a[0,0]
        assert exponent.denominator==1 or c==1
        scale=c**int(exponent) if exponent.denominator==1 else fmpq(1)
        z=a/c-self.const(1);pw=self.const(1);out=self.const(1);cc=Fraction(1)
        for k in range(1,self.R.N+1):
            cc*= (exponent-k+1)/k;pw=self.mm(z,pw);out+=rat(cc)*pw
        return scale*out


def rotation_qseed(L):
    S=Cart(L,p=32003);O=QOps(S.R)
    x=O.const(2);x[S.R.idx[(1,0,0)],0]=1
    y=O.zero();y[S.R.idx[(0,1,0)],0]=1
    z=O.const('-3/2');z[S.R.idx[(0,0,1)],0]=1
    q=O.mm(x,x)+O.mm(y,y);qi=O.power(q,-1)
    tt=4*O.mm(z,z)-2*q;ti=O.power(tt,Fraction(-1,2))
    a=2*O.mm(z,O.mm(qi,ti))
    B=[O.mm(a,x)-O.mm(qi,y),O.mm(a,y)+O.mm(qi,x),ti]
    pp=rat('-3/2')*O.power(tt,-1);pp[0,0]=0
    cv=[];cc=Fraction(6)
    for n in range(L+1):
        if n:cc*=(Fraction(3,2)-n+1)*Fraction(-2,3)/n
        cv.append(rat(cc))
    X=fmpq_mat(S.nunk,1)
    for j,(name,lev,comp,m) in enumerate(S.cols):
        X[j,0]=pp[m,0] if name=='p' else B[comp][m,0] if name=='B' else cv[m] if name=='c' else 0
    return S,X


def translation_qseed(L):
    sys.path.insert(0,'swarm/X17')
    from gaussian import series,holpoly
    S=Cart(L,p=32003);O=QOps(S.R);w,q,_=series(L)
    wp,qp=holpoly(w),holpoly(q)
    T=O.zero();re=O.zero();im=O.zero()
    for m,c in wp.items():
        if m in S.R.idx:T[S.R.idx[m],0]=rat(c[1])
    for m,c in qp.items():
        if m in S.R.idx:
            re[S.R.idx[m],0]=rat(c[0]);im[S.R.idx[m],0]=rat(c[1])
    psi=O.const(1)-T;I=O.const(1)+psi
    pp=-rat('1/2')*O.mm(I,I);pp[0,0]=0
    B=[re,-im,I];X=fmpq_mat(S.nunk,1)
    for j,(name,lev,comp,m) in enumerate(S.cols):
        X[j,0]=pp[m,0] if name=='p' else B[comp][m,0] if name=='B' else ([-1,2][m] if m<2 else 0) if name=='c' else (1 if m==0 else 0)
    return S,X


def qfields(S,X,W,e=None,verbose=False,compute_strain=True,full_gradient=False):
    """Polynomial residual, Jacobian times W, and H(e,W), exactly over Q."""
    O=QOps(S.R);n,q=O.n,W.ncols();second=e is not None
    def zero():return (O.zero(),O.zero(q),O.zero(),O.zero(q)) if second else (O.zero(),O.zero(q))
    def plus(a,b):return tuple(x+y for x,y in zip(a,b))
    def minus(a,b):return tuple(x-y for x,y in zip(a,b))
    def mul(a,b):
        value=O.mm(a[0],b[0]);grad=O.mm(a[0],b[1])+O.mm(b[0],a[1])
        if not second:return value,grad
        direct=O.mm(a[0],b[2])+O.mm(b[0],a[2])
        mixed=O.mm(a[0],b[3])+O.mm(b[0],a[3])+O.mm(a[2],b[1])+O.mm(b[2],a[1])
        return value,grad,direct,mixed
    def der(a,k):return tuple(O.d(v,k) for v in a)
    def scale(c,a):return tuple(c*v for v in a)
    def dot(a,b):
        out=zero()
        for k in range(3):out=plus(out,mul(a[k],b[k]))
        return out
    def cross(a,b):return [minus(mul(a[(k+1)%3],b[(k+2)%3]),mul(a[(k+2)%3],b[(k+1)%3])) for k in range(3)]
    def var(name,comp=0,profile=None):
        out=zero();ii,mm=S._csel[(name,comp)]
        pairs=[(int(i),int(m)) for i,m in zip(ii,mm) if profile is None or m==profile]
        for i,m in pairs:
            if profile is not None:m=0
            out[0][m,0]=X[i,0]
            for j in range(q):out[1][m,j]=W[i,j]
            if second:out[2][m,0]=e[i,0]
        return out
    pp=var('p');B=[var('B',k) for k in range(3)]
    one=zero();one[0][0,0]=1
    C=zero();D=zero();Cp=zero();pw=one
    for k in range(S.L):
        C=plus(C,mul(var('c',profile=k),pw))
        if k<S.L-1:
            D=plus(D,mul(var('d',profile=k),pw))
            Cp=plus(Cp,mul(scale(k+1,var('c',profile=k+1)),pw))
        pw=mul(pw,pp)
    if verbose:print('Q AD profiles assembled',flush=True)
    gp=[der(pp,k) for k in range(3)];F=dot(B,B);gxB=cross(gp,B)
    H=[plus(mul(C,B[k]),gxB[k]) for k in range(3)]
    J=[minus(der(B[(k+2)%3],(k+1)%3),der(B[(k+1)%3],(k+2)%3)) for k in range(3)]
    E1=[plus(mul(F,plus(J[k],mul(D,B[k]))),H[k]) for k in range(3)]
    E2=plus(plus(der(B[0],0),der(B[1],1)),der(B[2],2))
    E3=dot(B,gp);gF=[der(F,k) for k in range(3)];Q=dot(H,gF)
    out=[fmpq_mat(S.neq,q if j in (1,3) else 1) for j in range(4 if second else 2)]
    for name,comp,val in [('E1',k,E1[k]) for k in range(3)]+[('E2',0,E2),('E3',0,E3),('Q',0,Q)]:
        ii,mm=S._rsel[(name,comp)]
        for i,m in zip(ii,mm):
            for j in range(len(out)):
                for k in range(out[j].ncols()):out[j][int(i),k]=val[j][int(m),k]
    # Strain only at the spatial base point; keep the full AD expression
    # for a short, directly inspectable independent implementation.
    strain=fmpq_mat(9 if full_gradient else 6,q)
    if not compute_strain:return out,strain
    if full_gradient:
        for i in range(3):
            for j in range(3):
                a=mul(mul(C,F),der(H[i],j))
                b=mul(C,mul(H[i],gF[j]))
                c=mul(mul(F,minus(Cp,D)),mul(H[i],gp[j]))
                s=minus(minus(a,b),c)
                for k in range(q):strain[3*i+j,k]=s[1][0,k]
        return out,strain
    for row,(i,j) in enumerate([(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]):
        a=mul(mul(C,F),plus(der(H[i],j),der(H[j],i)))
        b=mul(C,plus(mul(H[i],gF[j]),mul(H[j],gF[i])))
        c=mul(mul(F,minus(Cp,D)),plus(mul(H[i],gp[j]),mul(H[j],gp[i])))
        s=minus(minus(a,b),c)
        for k in range(q):strain[row,k]=s[1][0,k]
    return out,strain


def qnull(A):
    rr,r=A.rref();piv=[next(j for j in range(A.ncols()) if rr[i,j]) for i in range(r)]
    free=[j for j in range(A.ncols()) if j not in set(piv)]
    N=fmpq_mat(A.ncols(),len(free))
    for k,j in enumerate(free):
        N[j,k]=1
        for i,jp in enumerate(piv):N[jp,k]=-rr[i,j]
    assert A*N==fmpq_mat(A.nrows(),len(free))
    return N,r


def hcat(*aa):
    M=fmpq_mat(aa[0].nrows(),sum(a.ncols() for a in aa));offset=0
    for a in aa:
        for i in range(a.nrows()):
            for j in range(a.ncols()):M[i,offset+j]=a[i,j]
        offset+=a.ncols()
    return M
