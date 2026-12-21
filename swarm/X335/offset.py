"""Axisymmetric part of the tapered constant-momentum-offset construction.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/offset.py
"""
import sys
import time
import numpy as np
from scipy.integrate import solve_ivp
from elongated import ShearGraph
from meridian import step


class OffsetGraph(ShearGraph):
    def __init__(self, *args, e0=.5, elongation=1., **kwargs):
        self.e02=e0**2
        super().__init__(*args, elongation=elongation, power=4, **kwargs)
        self.d=self.c/self.delta

    def profile(self, s):
        v=s/self.delta
        C,g,_=step(v)
        return self.d*s**4*C,self.d*s**3*(4*C+v*g)

    def velocities(self, s, raw):
        D,Q,GD,AD,G,A,*_=raw
        H,HD,T=self.shear
        F,Fp=self.profile(s)
        sigma=self.a*step(s/self.delta)[1]
        zeta=(Fp-GD-sigma*HD)/AD
        self.sigma=sigma
        beta=-F-zeta*Q-sigma*T/2
        return G+zeta*A+sigma*H,beta,zeta

    def solve(self, end, **kwargs):
        super().solve(end, **kwargs)
        def integrate(s, _):
            y=self.sol.sol(s)
            return np.array([self.a*step(s/self.delta)[1]*np.exp(2*y[-2])],dtype=float)
        self.change=solve_ivp(integrate,(-self.delta/4,-self.delta),[0.],
                              method='DOP853',rtol=4e-14,atol=1.e-18,
                              dense_output=True,max_step=self.delta/40)
        if not self.change.success:
            print("Offset quadrature failed",self.change.message,flush=True)
            sys.exit(3)
        self.offset=self.change.y[0,-1]
        return self

    def pulse(self, s):
        F,Fp=self.profile(s)
        if s<=self.start:
            return F,Fp,self.offset,0.
        if s>=-self.delta/4:
            return F,Fp,0.,0.
        y=self.sol.sol(s)
        _,beta,zeta=self.velocities(s,self.raw(s,y))
        Y=self.change.sol(s)[0]*np.exp(-2*y[-2])
        return F,Fp,Y,self.sigma-2*beta*Y

    def extra_momentum(self, s):
        if s>self.start:
            return super().extra_momentum(s)
        K0=self.elongation
        a=K0+1/K0
        I=np.sqrt(1-2*a*(K0*self.e02/2+s))
        Ia=np.sqrt(I*I+self.offset)
        return Ia-I,a*(1/I-1/Ia)

    def transform_core(self, s):
        K0=self.elongation
        I2=1-2*(K0+1/K0)*(K0*self.e02/2+s)
        return (1+self.offset/I2)**(-.5)


if __name__=="__main__":
    start=time.monotonic()
    for delta in (1/60,1/48):
        for a in (.5,.75,1.):
            ref=OffsetGraph(delta=delta,a=a,c=16*a,n=160,ntheta=224,modes=56).solve(1.12*delta)
            s,z,adv,p=ref.profile_check(120)
            print(f"d={delta:.6f} a={a} offset={ref.offset:.6f} iota={1/min(adv):.6f} "
                  f"z_min={z.min():.6f} z_max={z.max():.6f} z0={ref.get(0.).zeta.item():.6f} "
                  f"zend={z[-1]:.6f} drop={-p[-1]:.8f}",flush=True)
    ref.audit(13)
    print(f"Completed in {time.monotonic()-start:.1f} s")

