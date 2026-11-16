"""Generalized sinusoidal kappa^2 class, exact MHS third-order conditions.

P=0, T=nu*(1-D)/(2*kappa^2), kappa^2=A+B cos(2nu s), D=A^2-B^2.
The M23 zero-quadrupole class is D=1. All files written under X31 only.
"""
import sys
sys.path.insert(0,'swarm/M23')
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from engine_g0 import EngineG0

class EngineEllipse(EngineG0):
    def __init__(self, frequency=False, D_one=False, fifth=False):
        self.D_one=D_one
        names = ['k1','L','nui','omi','u','v','k0','nu','om','A','D'] if frequency else ['k1','L','nui','u','v','k0','nu','A','D']
        self.cnames = ['b20','b11','b02','c30','c21','c12','c03',
                       'e40','e31','e22','e13','e04','j2','j4','I2','pp','I4','pp2']
        if fifth:
            self.cnames += ['g50','g41','g32','g23','g14','g05','I6']
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names,self.ctx.gens()))
        g = self.g
        self.idx = {n:i for i,n in enumerate(names)}
        L,k,w,nu,ni,D,A = [g[n] for n in ['L','k0','k1','nu','nui','D','A']]
        self.relL=L*k-1
        self.relnu=ni*nu-1
        om = g['om'] if frequency else nu
        oi = g['omi'] if frequency else ni
        if frequency:
            self.relom=oi*om-1
        self.relE=w*w+om*om*k*k+om*om*D*L*L-2*om*om*A
        self.one=self.ctx.from_dict({tuple([0]*len(names)): fmpq(1)})
        self.zero=self.one-self.one
        self.eta=fmpq(1)
        self.u,self.v=g['u'],g['v']
        self.q=self.u*self.u+self.v*self.v
        self.dtab={'k0':w,'k1':self.red(-om*om*k+om*om*D*L**3),'L':self.red(-L*L*w)}
        self.a=L
        self.d=k
        self.sig=self.red(L*w*oi)
        self.b=self.red(k*self.sig)
        self.kap=k
        self.tau=self.red(g['I2']+(om-nu)*A+((nu-2*om)*D-nu)*L*L/2)
        self.nu,self.nui=nu,ni
        self.iota={0:nu,2:g['j2'],4:g['j4']}
        self.V,self.f,self.cond={},{},{}

    def red(self,p):
        while True:
            old=p
            p=EngineG0.red(self,p)
            if hasattr(self,'relom'):
                p=divmod(p,self.relom)[1]
            if self.D_one:
                p=p.subs({'D':1})
            if p==old:
                return p

if __name__ == '__main__':
    import time
    start=time.monotonic()
    E=EngineEllipse()
    E.setB();E.first_order()
    assert E.terminal(2)==0
    c2,Q2=E.level(2)
    coeff=E.collect(Q2)
    g=E.g
    nu,D,A,I=g['nu'],g['D'],g['A'],g['I2']
    assert coeff[(-8,0)] == -nu**4*(D-1)**2*(41*D-1)/6
    assert coeff[(-6,0)] == 2*nu**3*(D-1)**2*(18*nu*A-I)/3
    assert coeff[(-4,0)] == -(D-1)*(9*nu**4*(D-1)/2+2*nu**2*I**2/3)
    print('EXACT_Q_GENERALIZED_ELLIPSE_COEFFICIENTS_PASS',flush=True)
    print('R2=0. Q2 coefficients (kappa power,kappa prime power):',flush=True)
    for key,val in sorted(coeff.items()):
        print(key,val,flush=True)
    if '--third' in sys.argv:
        c3,Q3=E.level(3)
        for name,poly in [('C3',c3[2]),('Q3',Q3)]:
            print(name,flush=True)
            for key,val in sorted(E.collect(poly).items()):
                print(key,val,flush=True)
    print('seconds',time.monotonic()-start,flush=True)
