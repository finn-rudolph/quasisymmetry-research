"""Outward interval backend, with exact rational transverse harmonic inverse.

Only mpmath.iv arithmetic enters enclosure calculations. The 16-point Fourier
basis is algebraic (nested square roots), with exact coordinate-axis zeros.
"""
from fractions import Fraction
import numpy as np
import mpmath as mp
from exact_tower import Ring, Series, Tower, harms


def harmonic_inverse(n):
    dom=harms(n);cod=harms(n+1,kmax=n-1)
    M=[[Fraction(0) for _ in dom] for _ in range(len(dom))]
    for j,(k,t) in enumerate(dom):
        terms=([(1,'s',n)] if k==0 else
               [(k+1,'s',Fraction(n-k,2)),(k-1,'s',Fraction(-n-k,2))]) if t=='c' else [
               (k-1,'c',Fraction(n+k,2)),(k+1,'c',Fraction(k-n,2))]
        for kk,tt,a in terms:
            if (kk,tt) in cod:M[cod.index((kk,tt))][j]+=a
    M[-1][dom.index((n,'c'))]=Fraction(1)
    B=[[Fraction(int(i==j)) for j in range(len(dom))] for i in range(len(dom))]
    for j in range(len(dom)):
        i=next(i for i in range(j,len(dom)) if M[i][j]);M[i],M[j]=M[j],M[i];B[i],B[j]=B[j],B[i]
        a=M[j][j];M[j]=[v/a for v in M[j]];B[j]=[v/a for v in B[j]]
        for i in range(len(dom)):
            if i==j:continue
            a=M[i][j];M[i]=[u-a*v for u,v in zip(M[i],M[j])];B[i]=[u-a*v for u,v in zip(B[i],B[j])]
    return B,dom,cod


class IntervalRing(Ring):
    def __init__(self,K,digits):
        super().__init__(K,0);mp.iv.dps=digits;self.digits=digits
    def scalar(self,x):
        if hasattr(x,'_mpi_'):return x
        if isinstance(x,(tuple,list)):return mp.iv.mpf([str(v) for v in x])
        if isinstance(x,Fraction):return mp.iv.mpf(x.numerator)/x.denominator
        return mp.iv.mpf(str(x))
    def vector(self,x):
        a=np.asarray(x);return np.array([self.scalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def invscalar(self,x):
        a=np.asarray(x)
        if a.ndim==0:
            v=self.scalar(a.item())
            if 0 in v:raise ZeroDivisionError('interval denominator contains zero')
            return 1/v
        return np.array([self.invscalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def const(self,x,tangent=None):
        c=np.full((1,self.L),mp.iv.mpf(0),dtype=object);c[0,0]=self.scalar(x);d=None
        if tangent is not None:
            d=np.full((1,self.L,self.D),mp.iv.mpf(0),dtype=object);d[0,0]=self.vector(tangent)
        return Series(self,c,self.K,d)
    def mat(self,a,b):return a@b


class IntervalTower(Tower):
    def __init__(self,N,K,planar=False,infl=False,digits=100):
        super().__init__(N,K,0,planar,infl);self.r=r=IntervalRing(K,digits)
        assert self.nz==16
        z,o=mp.iv.mpf(0),mp.iv.mpf(1);u=mp.iv.sqrt(2)
        a=mp.iv.sqrt(2+u)/2;b=u/2;c=mp.iv.sqrt(2-u)/2
        co=[o,a,b,c,z,-c,-b,-a,-o,-a,-b,-c,z,c,b,a]
        self.bases={}
        for k in range(9):
            self.bases[k,'c']=np.array([co[(k*j)%16] for j in range(16)],dtype=object)
            self.bases[k,'s']=np.array([co[(k*j-4)%16] for j in range(16)],dtype=object)
        allh=[(0,'c')]+[(k,t) for k in range(1,8) for t in ('c','s')]
        self.Dz=np.full((16,16),z,dtype=object)
        for k,t in allh:
            db=(-k if t=='c' else k)*self.bases[k,'s' if t=='c' else 'c']
            self.Dz+=db[:,None]*self.pm([(k,t)])
        for n in range(2,N+1):
            inv,dom,cod=harmonic_inverse(n)
            self.Dinv[n]=(np.array([[r.scalar(v) for v in row[:len(cod)]] for row in inv],dtype=object),dom,cod)
    def inputs(self,xf,directions=None):
        if directions is not None:directions=self.r.vector(directions)
        return super().inputs(self.r.vector(xf),directions)
