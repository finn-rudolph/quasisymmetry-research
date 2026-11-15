"""Decimal intervals with independent downward/upward arithmetic contexts.

Each endpoint operation is correctly rounded by libmpdec. No transcendental
operations are implemented: the few Fourier constants are imported as rigorous
mpmath interval endpoints (exact binary rational -> directed decimal division).
"""
from decimal import Decimal,Context,ROUND_FLOOR,ROUND_CEILING
from fractions import Fraction
import numpy as np
from interval_tower import IntervalTower,IntervalRing


class DI:
    __slots__=('lo','hi')
    down=Context(prec=100,rounding=ROUND_FLOOR)
    up=Context(prec=100,rounding=ROUND_CEILING)
    @classmethod
    def precision(cls,digits):
        cls.down=Context(prec=digits,rounding=ROUND_FLOOR)
        cls.up=Context(prec=digits,rounding=ROUND_CEILING)
    def __init__(self,x=0,hi=None):
        if hi is not None:self.lo,self.hi=x,hi;return
        if isinstance(x,(bool,np.bool_)):x=int(x)
        if isinstance(x,DI):self.lo,self.hi=x.lo,x.hi;return
        if hasattr(x,'_mpi_'):
            self.lo=self.endpoint(x._mpi_[0],self.down);self.hi=self.endpoint(x._mpi_[1],self.up);return
        if isinstance(x,(tuple,list)):
            self.lo,self.hi=Decimal(str(x[0])),Decimal(str(x[1]));return
        if isinstance(x,Fraction):
            self.lo=self.down.divide(Decimal(x.numerator),Decimal(x.denominator));self.hi=self.up.divide(Decimal(x.numerator),Decimal(x.denominator));return
        self.lo=self.hi=x if isinstance(x,Decimal) else Decimal(str(x))
    @staticmethod
    def endpoint(t,ctx):
        sign,man,exp,bc=t
        if bc<0:raise ArithmeticError('nonfinite interval endpoint')
        num=(-man if sign else man)*(2**max(exp,0));den=2**max(-exp,0)
        return ctx.divide(Decimal(num),Decimal(den))
    def __bool__(self):return bool(self.lo or self.hi)
    def __neg__(self):return DI(self.hi.copy_negate(),self.lo.copy_negate())
    def __add__(self,b):
        if isinstance(b,np.ndarray):return NotImplemented
        if not isinstance(b,DI):b=DI(b)
        if not b:return self
        if not self:return b
        return DI(self.down.add(self.lo,b.lo),self.up.add(self.hi,b.hi))
    __radd__=__add__
    def __sub__(self,b):return self+-DI(b)
    def __rsub__(self,b):return DI(b)+-self
    def __mul__(self,b):
        if isinstance(b,np.ndarray):return NotImplemented
        if isinstance(b,(bool,np.bool_)):return self if b else DI(0)
        if not isinstance(b,DI):b=DI(b)
        if not self:return self
        if not b:return b
        if b.lo==b.hi==1:return self
        if self.lo==self.hi==1:return b
        if self.lo>=0 and b.lo>=0:
            return DI(self.down.multiply(self.lo,b.lo),self.up.multiply(self.hi,b.hi))
        if self.hi<=0 and b.hi<=0:
            return DI(self.down.multiply(self.hi,b.hi),self.up.multiply(self.lo,b.lo))
        if self.lo>=0 and b.hi<=0:
            return DI(self.down.multiply(self.hi,b.lo),self.up.multiply(self.lo,b.hi))
        if self.hi<=0 and b.lo>=0:
            return DI(self.down.multiply(self.lo,b.hi),self.up.multiply(self.hi,b.lo))
        lows=[self.down.multiply(a,c) for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        highs=[self.up.multiply(a,c) for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return DI(min(lows),max(highs))
    __rmul__=__mul__
    def inv(self):
        if self.lo<=0<=self.hi:raise ZeroDivisionError('interval contains zero')
        return DI(self.down.divide(Decimal(1),self.hi),self.up.divide(Decimal(1),self.lo))
    def __truediv__(self,b):return self*DI(b).inv()
    def __rtruediv__(self,b):return DI(b)*self.inv()
    def __contains__(self,b):
        b=DI(b);return self.lo<=b.lo and b.hi<=self.hi
    def __repr__(self):return f'DI({self.lo},{self.hi})'


class DirectedRing(IntervalRing):
    def scalar(self,x):return DI(x)
    def invscalar(self,x):
        a=np.asarray(x)
        if a.ndim==0:return DI(a.item()).inv()
        return np.array([self.invscalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def const(self,x,tangent=None):
        from exact_tower import Series
        c=np.full((1,self.L),DI(0),dtype=object);c[0,0]=DI(x);d=None
        if tangent is not None:
            d=np.full((1,self.L,self.D),DI(0),dtype=object);d[0,0]=self.vector(tangent)
        return Series(self,c,self.K,d)


class DirectedTower(IntervalTower):
    def __init__(self,N,K,planar=False,infl=False,digits=100):
        super().__init__(N,K,planar,infl,digits=digits)
        DI.precision(digits);self.r=DirectedRing(K,digits)
        self.bases={h:self.r.vector(a) for h,a in self.bases.items()}
        self.Dz=self.r.vector(self.Dz)
        self.Dinv={n:(self.r.vector(a),dom,cod) for n,(a,dom,cod) in self.Dinv.items()}
