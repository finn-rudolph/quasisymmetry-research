"""100-digit decimal arithmetic backend for the same tower (numerical evidence).
Python decimal's arithmetic is in C; mpmath is used only to initialise trigonometry.
"""
from decimal import Decimal, getcontext
import numpy as np
import mpmath as mp
from exact_tower import Ring,Series,Tower,harms


class DecimalRing(Ring):
    def __init__(self,K,digits=100):
        super().__init__(K,0); getcontext().prec=digits; self.digits=digits
    def scalar(self,x):
        if isinstance(x,Decimal):return x
        return Decimal(str(x))
    def vector(self,x):
        a=np.asarray(x)
        return np.array([self.scalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def invscalar(self,x):
        a=np.asarray(x)
        if a.ndim==0:return Decimal(1)/self.scalar(a.item())
        return np.array([self.invscalar(v) for v in a.ravel()],dtype=object).reshape(a.shape)
    def const(self,x,tangent=None):
        c=np.full((1,self.L),Decimal(0),dtype=object);c[0,0]=self.scalar(x)
        d=None
        if tangent is not None:
            d=np.full((1,self.L,self.D),Decimal(0),dtype=object)
            d[0,0]=np.array([self.scalar(v) for v in tangent],dtype=object)
        return Series(self,c,self.K,d)
    def mat(self,a,b):
        # Inputs must be Decimal/integer, never an approximate float constant.
        return a@b


class DecimalTower(Tower):
    def __init__(self,N,K,planar=False,infl=False,digits=100):
        super().__init__(N,K,0,planar,infl)
        self.r=r=DecimalRing(K,digits); mp.mp.dps=digits+15
        self.bases={}
        for k in range(self.nz//2+1):
            self.bases[k,'c']=np.array([Decimal(str(mp.cospi(mp.mpf(2*k*j)/self.nz))) for j in range(self.nz)],dtype=object)
            self.bases[k,'s']=np.array([Decimal(str(mp.sinpi(mp.mpf(2*k*j)/self.nz))) for j in range(self.nz)],dtype=object)
        allh=[(0,'c')]+[(k,t) for k in range(1,self.nz//2) for t in ('c','s')]
        self.Dz=np.full((self.nz,self.nz),Decimal(0),dtype=object)
        for k,t in allh:
            db=(-k if t=='c' else k)*self.bases[k,'s' if t=='c' else 'c']
            self.Dz+=db[:,None]*self.pm([(k,t)])
        for n in range(2,N+1):
            dom=harms(n);cod=harms(n+1,kmax=n-1);SM=self.sm(dom)
            DY=n*self.bases[1,'s'][:,None]*SM+self.bases[1,'c'][:,None]*(self.Dz@SM)
            M=self.pm(cod)@DY
            e=np.full((1,len(dom)),Decimal(0),dtype=object);e[0,dom.index((n,'c'))]=Decimal(1)
            M=np.vstack([M,e]); mm=mp.matrix([[mp.mpf(str(v)) for v in row] for row in M]);inv=mm**-1
            di=np.array([[Decimal(str(inv[i,j])) for j in range(len(cod))] for i in range(len(dom))],dtype=object)
            self.Dinv[n]=(di,dom,cod)
    def inputs(self,xf,directions=None):
        if directions is not None:
            directions=np.array([[self.r.scalar(x) for x in row] for row in directions],dtype=object)
        return super().inputs(np.array([self.r.scalar(x) for x in xf],dtype=object),directions)
