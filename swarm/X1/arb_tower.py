"""Rigorous Arb ball backend from the already installed python-flint package."""
import numpy as np
from fractions import Fraction
from flint import arb,ctx
from exact_tower import Ring,Series,Tower
from interval_tower import harmonic_inverse


class ArbRing(Ring):
    def __init__(self,K,digits):
        super().__init__(K,0);ctx.dps=digits;self.digits=digits
    def scalar(self,x):
        if isinstance(x,arb):return x
        if isinstance(x,Fraction):return arb(x.numerator)/x.denominator
        if isinstance(x,(bool,np.bool_)):return arb(int(x))
        if isinstance(x,(tuple,list)):
            a,b=arb(str(x[0])),arb(str(x[1]));return (a+b)/2+arb(0,((b-a)/2).abs_upper())
        return arb(str(x))
    def vector(self,x):
        a=np.asarray(x);return np.array([self.scalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def invscalar(self,x):
        a=np.asarray(x)
        if a.ndim==0:
            v=self.scalar(a.item())
            if 0 in v:raise ZeroDivisionError('ball denominator contains zero')
            return 1/v
        return np.array([self.invscalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def const(self,x,tangent=None):
        c=np.full((1,self.L),arb(0),dtype=object);c[0,0]=self.scalar(x);d=None
        if tangent is not None:
            d=np.full((1,self.L,self.D),arb(0),dtype=object);d[0,0]=self.vector(tangent)
        return Series(self,c,self.K,d)
    def mat(self,a,b):return a@b


class ArbTower(Tower):
    def __init__(self,N,K,planar=False,infl=False,digits=100):
        super().__init__(N,K,0,planar,infl);self.r=r=ArbRing(K,digits)
        assert self.nz==16
        z,o=arb(0),arb(1);u=arb(2).sqrt();a=(2+u).sqrt()/2;b=u/2;c=(2-u).sqrt()/2
        co=[o,a,b,c,z,-c,-b,-a,-o,-a,-b,-c,z,c,b,a];self.bases={}
        for k in range(9):
            self.bases[k,'c']=np.array([co[(k*j)%16] for j in range(16)],dtype=object)
            self.bases[k,'s']=np.array([co[(k*j-4)%16] for j in range(16)],dtype=object)
        allh=[(0,'c')]+[(k,t) for k in range(1,8) for t in ('c','s')]
        self.Dz=np.full((16,16),z,dtype=object)
        for k,t in allh:
            db=(-k if t=='c' else k)*self.bases[k,'s' if t=='c' else 'c'];self.Dz+=db[:,None]*self.pm([(k,t)])
        for n in range(2,N+1):
            inv,dom,cod=harmonic_inverse(n)
            self.Dinv[n]=(np.array([[r.scalar(v) for v in row[:len(cod)]] for row in inv],dtype=object),dom,cod)
    def inputs(self,xf,directions=None):
        if directions is not None:directions=self.r.vector(directions)
        return super().inputs(self.r.vector(xf),directions)
