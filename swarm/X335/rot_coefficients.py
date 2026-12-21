"""Direct coefficient matching of equation (1) in quartic.md.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/rot_coefficients.py
"""
import argparse
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy import fft
from meridian import diff, step, maxabs
from power import Series, RotSurface, kepler

R_OVER_AD = 8.985133980635603902323999643974422
DREF = 1/48


def integrate(nodes, intervals, orders):
    """Piecewise Chebyshev interpolation and cumulative integrals."""
    V = np.zeros((len(nodes),len(nodes)),dtype=nodes.dtype)
    j = 0
    for a,b,n in zip(intervals, intervals[1:],orders):
        L = slice(j,j+n+1)
        v = (nodes[L]-a)*(2/(b-a))-1
        M = fft.dct(np.eye(n+1,dtype=nodes.dtype)[::-1],type=1,axis=0)/n
        M[0] /= 2
        M[-1] /= 2
        primitive = cheb.chebint(M,lbnd=-1,axis=0)*(b-a)/2
        V[L,L] += cheb.chebvander(v,n+1)@primitive
        V[j+n+1:,L] += cheb.chebval(1.,primitive)
        j += n
    return V


class TaylorReference:
    def __init__(self, degree=9, nt=144, kt=52, a=24, c=2400,
                 kappa=-.25, d=DREF, panels=6, order=22, precision=False):
        self.nt,self.kt = nt,kt
        self.n = n = degree+1
        self.a,self.c,self.kappa,self.d = a,c,kappa,d
        self.K = 1.5
        dtype = self.dtype = np.longdouble if precision else np.float64
        pi = np.arccos(dtype(-1))
        self.t = t = (np.arange(nt)*2*pi/nt).reshape((1,1,nt,1))
        edges = np.r_[np.linspace(-1.,-.25,panels+1),0.,1.]
        orders = [order]*panels+[degree+1,degree+1]
        self.edges,self.orders = edges,orders
        parts = [a0+(b0-a0)*(.5-.5*np.cos(np.arange(j+1)*pi/j))
                 for a0,b0,j in zip(edges,edges[1:],orders)]
        self.V = np.concatenate([p[:-1] for p in parts]+[np.array([1.])])
        self.i0 = panels*order+degree+1
        self.intmat = integrate(self.V,edges,orders)
        # Match the Kepler coefficients on the positive ray v=1.
        eps = np.zeros((n,1,1,1,1), dtype=dtype)
        eps[1] = 1.
        xk = kepler(Series(eps)*d,t,self.K)
        self.xinit = xk.a*(-1.)**np.arange(n)[:,None,None,None,None]
        base = RotSurface(xk)
        self.HK = base.dD(base.H).a
        self.AD = base.dD(base.A).a[0].item()
        self.q0 = base.Q.a[0].item()
        self.X = np.zeros((n,len(self.V),1,nt,3), dtype=dtype)
        self.X[0] = xk.a[0]

    def prescribed(self):
        n = self.n
        v = self.V.astype(self.dtype).reshape((-1,1,1,1))
        C,g,h = np.asarray([step(x) for x in self.V]).T.reshape((3,-1,1,1,1))
        a,c,d,kappa = self.a,self.c,self.d,self.kappa
        Y = Series.constant(-a*d*d*g,n).shift(2)
        yp = Series.constant(-a*d*h,n).shift(1)
        F = Series.constant(c*d**5*v**4*C,n).shift(5)
        fp = Series.constant(c*d**4*v**3*(4*C+v*g),n).shift(4)
        j = np.arange(n)[:,None,None,None,None]
        hk = Series(self.HK*v**j)
        hkp = Series(np.concatenate((self.HK[1:],0*self.HK[:1]))*(j+1)*v**j/d)
        self.DT = (F+Y*(hk+kappa*Y)).a
        self.fp = (fp+yp*(hk+2*kappa*Y)+Y*hkp).a
        self.Y,self.yp = Y.a,yp.a

    def integral(self, u):
        return (self.intmat@u.reshape(len(self.V),-1)).reshape(u.shape)

    def match(self, verbose=True):
        self.prescribed()
        self.D = np.empty_like(self.DT)
        self.zeta = np.empty_like(self.DT)
        self.beta = np.empty_like(self.DT)
        self.Q = np.empty_like(self.DT)
        self.G = np.empty_like(self.X)
        start = time.monotonic()
        if verbose:
            print(f"Reference epsilon=delta/{self.d:.8f} a={self.a} c={self.c} "
                  f"kappa={self.kappa} n_t={self.nt} cutoff={self.kt} "
                  f"nodes={len(self.V)} dtype={self.dtype}")
            print(f"Seed AD={self.AD:.16f}, Q={self.q0:.16f}, HD={self.HK[0].item():.16f}")
            print("j    |X_j|     D-DT      zeta_j(0)      zeta_j(1)    |G_j|    seconds")
        for j in range(self.n):
            for i in range(0,len(self.V),48):
                ix = slice(i,i+48)
                S = RotSurface(Series(self.X[:j+1,ix]))
                G,beta,zeta = S.velocities(*(Series(q[:j+1,ix]) for q in (self.fp,self.Y,self.yp)))
                self.D[j,ix],self.Q[j,ix] = S.D.a[j],S.Q.a[j]
                self.zeta[j,ix],self.beta[j,ix],self.G[j,ix] = zeta.a[j],beta.a[j],G.a[j]
                del S,G,beta,zeta
            if j+1 < self.n:
                r = self.xinit[j+1]+self.d*self.integral(self.G[j])
                self.X[j+1] = diff(r,0,self.kt)
            if verbose:
                print(f"{j:2d} {maxabs(self.X[j]):.3e} {maxabs(self.D[j]-self.DT[j]):.2e} "
                      f"{self.zeta[j,self.i0].item():+.9e} {self.zeta[j,-1].item():+.9e} "
                      f"{maxabs(self.G[j]):.3e} {time.monotonic()-start:6.1f}",flush=True)
        logb = np.stack([self.d*self.integral(x) for x in self.beta])
        b = Series(logb).shift().exp()
        dp = b*b*Series(self.zeta)
        pressure = np.stack([self.d*self.integral(x) for x in dp.a])
        self.b,self.p = b.a,(1+Series(pressure).shift()).a
        self.guard()
        return self

    def guard(self):
        vals = [self.AD+0.918917028726897, self.q0-1.998609821610618,
                self.HK[0].item()+.24577569568372607]
        leading = -self.a*self.d**3*R_OVER_AD
        errors = [maxabs(vals), maxabs(self.zeta[:3,self.i0:]),
                  maxabs(self.zeta[3,self.i0:]/leading-1)]
        print("Seed error, lower exterior zeta coefficients, relative leading error:",
              *(f"{e:.4e}" for e in errors),flush=True)
        if not np.all(np.isfinite(self.X)) or max(errors) > .0002:
            print("Seed or leading pressure test failed")
            sys.exit(3)

    def compare(self, eps):
        from elongated import ShearGraph
        delta = self.d*eps
        ref = ShearGraph(delta=delta,a=self.a,c=self.c,quadratic=self.kappa,
                         n=self.nt, modes=60, ntheta=240, power=4).solve(delta*1.12)
        ix = np.unique(np.r_[np.arange(0,self.i0,max(self.i0//14,1)),
                            np.arange(self.i0,len(self.V))])
        states = [ref.get(delta*v) for v in self.V[ix]]
        print(f"Independent graph calculation, delta={delta:.10f}, epsilon={eps}")
        print("through j  max X diff   max b diff   max p diff   max zeta diff")
        for j in range(3,self.n):
            e = []
            for name in ('X','b','p','zeta'):
                value = Series(getattr(self,name)[:j+1,ix]).value(eps)
                target = np.stack([getattr(s,name) for s in states]).reshape(value.shape)
                e.append(maxabs(value-target))
            print(f"{j:4d}       "+"  ".join(f"{d:.4e}" for d in e),flush=True)
        return e


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--degree",type=int,default=10)
    p.add_argument("--nt",type=int,default=144)
    p.add_argument("--kt",type=int,default=52)
    p.add_argument("--panels",type=int,default=6)
    p.add_argument("--order",type=int,default=22)
    p.add_argument("--eps",type=float,nargs="+",default=[.25,.5,1.])
    p.add_argument("--precision",action="store_true")
    p.add_argument("--pressure",action="store_true")
    args = vars(p.parse_args())
    eps = args.pop('eps')
    if args.pop('pressure'):
        args.update(a=72,c=48000,kappa=-.2)
    start = time.monotonic()
    ref = TaylorReference(**args).match()
    for e in eps:
        err = ref.compare(e)
        if not np.all(np.isfinite(err)):
            print("Nonfinite comparison")
            sys.exit(3)
    print(f"Completed in {time.monotonic()-start:.1f} s")

