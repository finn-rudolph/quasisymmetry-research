"""Controlled change of winding on the rotational pressure interval.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/elongated.py
"""
import time
import numpy as np
from scipy import fft
from numpy.polynomial import chebyshev as cheb

from eccentric import SpectralGraph
from meridian import dot, rot, step, maxabs


class ShearGraph(SpectralGraph):
    def __init__(self, *args, elongation=1.5, quadratic=0., power=3, **kwargs):
        self.elongation = elongation
        self.quadratic = quadratic
        if elongation == 1:
            raise ValueError("This test uses a changed aspect ratio")
        super().__init__(*args, **kwargs)
        if power not in (3, 4):
            raise ValueError("Choose cubic or quartic D")
        self.power = power
        if power == 4:
            self.d = self.c*self.delta
        zero = np.zeros(2*self.ntheta+2,dtype=np.longdouble)
        vals = []
        pi = np.arccos(np.longdouble(-1))
        for s in (np.cos(np.arange(33)*pi/32)-1)*self.delta/2:
            self.raw(s, zero)
            vals.append(self.shear[1])
        coeff = fft.dct(np.asarray(vals), type=1)[:23]/32
        coeff[0] /= 2
        self.HK = cheb.Chebyshev(coeff, domain=(-self.delta,0))
        self.HKp = self.HK.deriv()

    def pulse(self, s):
        j = self.power
        if s >= -self.delta/4:
            return self.d*s**j, j*self.d*s**(j-1), 0., 0.
        if s <= -self.delta:
            return 0., 0., 0., 0.
        v = s/self.delta
        C,g,h = step(v)
        Y = -self.a*self.delta**2*g
        Yp = -self.a*self.delta*h
        return (self.d*s**j*C+Y*(self.HK(s)+self.quadratic*Y),
                self.d*s**(j-1)*(j*C+v*g)+Yp*(self.HK(s)+2*self.quadratic*Y)+Y*self.HKp(s),Y,Yp)

    def profile(self, s):
        return self.pulse(s)[:2]

    def velocities(self, s, raw):
        D,Q,GD,AD,G,A,*_ = raw
        H,HD,T = self.shear
        F,Fp,Y,Yp = self.pulse(s)
        a,b = Fp-GD, Yp-2*Y*F
        c,d = 2*Y*Q, 1+Y*T
        den = AD*d-HD*c
        zeta, sigma = (a*d-b*HD)/den, (b*AD-a*c)/den
        self.sigma = sigma
        beta = -F-zeta*Q-sigma*T/2
        return G+zeta*A+sigma*H, beta, zeta

    def extra_momentum(self, s):
        """Return the additive azimuthal momentum divided by b, and its derivative."""
        _, _, Y, Yp = self.pulse(s)
        if Y == 0 and Yp == 0:
            return 0., 0.
        y = self.sol.sol(s)
        raw = self.raw(s, y)
        r, R, M = raw[-3:]
        gs, _, _ = self.velocities(s, raw)
        gs = self.dt(gs, 0, self.modes)
        g = 1+y[self.ntheta:-2]
        e = np.sqrt(1/9+2*(s+y[:self.ntheta])/self.elongation)
        rq = self.C/(self.elongation*e)
        Rq = 2*r*rq-2*self.elongation*self.S**2
        Ms = ((r*gs+(rq-r*Rq/R)*g*g)/R).mean()
        I = np.sqrt(1/(M*M)+Y)
        return I-1/M, (-2*Ms/M**3+Yp)/(2*I)+Ms/M**2

    def audit(self, samples=13):
        y0 = np.zeros(2*self.ntheta+2, dtype=np.longdouble)
        D,Q,GD,AD,*_ = self.raw(0., y0)
        print(f"Seed D={D:.3g} AD={AD:.10f} Q={Q:.10f} HD={self.HK(0.):.10f}")
        print("s         D-F      p-1          zeta        beta       wind    "
              "grad(det)   force       GS         m-tail ")
        for s in np.linspace(-self.delta, self.end/1.12, samples):
            y = self.sol.sol(s)
            S = self.get(s)
            raw = self.raw(s,y)
            D,Q,GD,AD,G,A,r,R,M = raw
            gs, beta, zeta = self.velocities(s, raw)
            F,Fp,Y,Yp = self.pulse(s)
            qadv = np.sqrt(1+M*M*Y)
            R = dot(S.U,S.U)
            cp, cps = self.extra_momentum(s)
            c = cp/R
            cv = cps/R-c*2*dot(S.U,rot(S.Xs))/R
            ct = -c*2*dot(S.U,S.Ut)/R
            B = S.T+c*S.U
            Bt = S.Tt+ct*S.U+c*S.Ut
            Bs = beta*B+S.Ts+cv*S.U+c*rot(S.Xs)
            Ba = rot(B)
            area = np.cross(S.T,S.U)
            det = dot(S.Xs,area)
            J = (np.cross(area,Bs)+np.cross(np.cross(S.U,S.Xs),Bt)
                 +np.cross(np.cross(S.Xs,S.T),Ba))/det
            err = np.cross(J,B)-zeta*area/det
            acc = dot(Bt+c*Ba,S.Xs)-dot(B,Bs)-zeta
            tail = fft.rfft(gs)[self.modes+1:]/self.ntheta
            print(f"{s: .5f} {D-F: .2e} {S.p-1: .6e} {zeta: .4e} "
                  f"{beta: .4e} {qadv:.6f} {maxabs(det-1):.2e} "
                  f"{maxabs(err):.2e} {maxabs(acc):.2e} {maxabs(tail):.2e}",flush=True)

    def profile_check(self, ns=100):
        z, adv, p, active = [], [], [], []
        for s in np.linspace(-self.delta, self.end/1.12, ns+1)[1:]:
            y = self.sol.sol(s)
            state = self.raw(s,y)
            M = state[-1]
            gs,beta,zeta = self.velocities(s,state)
            F,Fp,Y,Yp = self.pulse(s)
            z.append(zeta)
            adv.append(np.sqrt(1+M*M*Y))
            p.append(y[-1])
            active.append(s)
        return np.array([active,z,adv,p])


if __name__ == "__main__":
    start = time.monotonic()
    for m in (56, 64, 68, 72):
        ref = ShearGraph(delta=1/48, a=24, c=144000, quadratic=-.25,
                         n=192, ntheta=256, modes=m).solve(1.12/40)
        s,z,adv,p = ref.profile_check(500)
        print(f"m={m:3d} zmin={z.min():.10f} zmax={z.max():.3e} "
              f"z0={ref.get(0.).zeta.item():.10f} zend={z[-1]:.10f} "
              f"qmin={adv.min():.10f} dp={p[-1]:.10f}", flush=True)
        ref.audit(7)
    print(f"Completed in {time.monotonic()-start:.1f} s")
