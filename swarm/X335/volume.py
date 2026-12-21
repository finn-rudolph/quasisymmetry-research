"""Numerical exterior using a volume coordinate and the same magnetic time.

z and h are interpolated on radial Gauss panels and periodic grids in alpha,t.
The shape s(v,alpha)=v+u has h=u_v.  The determinant in (v,t,alpha) is one.
See volume.md. This diagnostic is not an interval certificate.
"""
import argparse
import sys
import time
import numpy as np
from numpy.polynomial import legendre as leg
from numpy.polynomial import chebyshev as cheb
from scipy import fft
from scipy.linalg import lu_factor, lu_solve
from meridian import (Reference, Surface, av, diff, dot, grid, maxabs, rot)
from eccentric import SpectralGraph


class Variation:
    """Exact finite increments, or differential, of all surface quantities."""
    def __init__(self, base, t, u, tt, ut, linear=False):
        S = base
        self.t, self.u = t, u
        T, U = S.T, S.U
        a, b, c = S.a, S.b0, S.c0
        da, db, dc = 2*dot(T, t), dot(T, u)+dot(U, t), 2*dot(U, u)
        dn = np.cross(T, u)+np.cross(t, U)
        dh = c*da+a*dc-2*b*db
        if not linear:
            da2, db2, dc2 = dot(t, t), dot(t, u), dot(u, u)
            da, db, dc = da+da2, db+db2, dc+dc2
            dh += c*da2+a*dc2-2*b*db2 + da*dc-db**2
            dn += np.cross(t, u)
        den = S.area if linear else S.area+dh
        dn = self.dn = (dn-S.n*dh)/den
        dl, dm, do = (dc-S.l*dh)/den, (-db-S.m*dh)/den, (da-S.o*dh)/den
        df, dg = -2*(dot(tt, S.n)+dot(S.Tt, dn)), -2*(dot(ut, S.n)+dot(S.Ut, dn))
        if not linear:
            df -= 2*dot(tt, dn)
            dg -= 2*dot(ut, dn)
        self.l, self.m, self.o = l, m, o = (S.l, S.m, S.o) if linear else (S.l+dl, S.m+dm, S.o+do)
        dk1 = l*df+m*dg+dl*S.f+dm*S.g
        dk2 = m*df+o*dg+dm*S.f+do*S.g
        dra = (av(dk2)-S.ra*av(do))/av(o)
        dla = (-av(dm)-S.la*av(do))/av(o)
        dv1 = dl+S.la*dm+dla*m
        dv2 = dm+S.la*do+dla*o
        mu1 = dk1-S.ra*dm-dra*m
        mu2 = dk2-S.ra*do-dra*o
        self.D, self.Q = av(mu1), av(dv1)
        self.dv1, self.dv2 = dv1, dv2
        w = diff(np.concatenate((-mu1, -mu2, -dv1, -dv2), axis=-1), -1)
        self.r, self.p, self.j, self.q = np.split(w, 4, axis=-1)
        self.G = dn+t*S.eta1+u*S.eta2+T*self.r+U*self.p
        self.A = t*S.xi1+u*S.xi2+T*self.j+U*self.q
        if not linear:
            self.G += t*self.r+u*self.p
            self.A += t*self.j+u*self.q


class Panels:
    """Gauss integration with a global Volterra matrix on geometric panels."""
    def __init__(self, end, panels, deg, ratio):
        self.end, self.panels, self.deg = end, panels, deg
        y, w = leg.leggauss(deg)
        V = leg.legvander(y, deg-1)
        self.vi = np.linalg.inv(V)
        self.ip = leg.legint(np.eye(deg), lbnd=-1)
        local = leg.legvander(y, deg) @ self.ip @ self.vi
        self.bounds = b = end*ratio**np.arange(-panels, 1, dtype=float)
        self.width = width = np.diff(b)
        self.s = (b[:-1, None]+width[:, None]*(1+y)/2).ravel()
        self.V = np.kron(np.tri(panels, k=-1), np.tile(w, (deg, 1)))+np.kron(np.eye(panels), local)
        self.V *= np.repeat(width/2, deg)
        self.last = (width[:, None]/2*w).ravel()

    def integral(self, x, at=None):
        mat = self.V if at is None else self.matrix(at, True)
        return (mat@x.reshape(len(x), -1)).reshape(mat.shape[:1]+x.shape[1:])

    def matrix(self, at, integrate=False):
        x = np.atleast_1d(at)
        order = self.deg
        H = np.zeros((len(x), order*self.panels))
        for i, t in enumerate(x):
            j = np.clip(np.searchsorted(self.bounds, t)-1, 0, self.panels-1)
            y = 2*(t-self.bounds[j])/self.width[j]-1
            r = j*order
            if integrate:
                H[i, :r] = self.last[:r]
                M = leg.legvander(y, order) @ self.ip*self.width[j]/2
            else:
                M = leg.legvander(y, order-1)
            H[i, r:r+order] = M @ self.vi
        return H


def change_series(v, coeffs, degree=8):
    result = []
    for j in range(degree):
        coeffs = coeffs.deriv()/(j+1)
        result.append(coeffs(v))
    return np.array(result)


def increments(series, u):
    ans = 0
    for a in series[::-1]:
        ans = u*(a+ans)
    return ans


def compact_reference(ref, v):
    states = [ref.get(s) for s in v]
    collect = lambda key: np.asarray([getattr(s, key) for s in states], dtype=float)[:, None, ...]
    S = Surface(*(collect(key) for key in ('T', 'U', 'Tt', 'Ut')))
    S.X, S.Xs, S.Ts, S.Tts = (collect(key) for key in ('X', 'Xs', 'Ts', 'Tts'))
    S.zeta, S.beta = (collect(key) for key in ('zeta', 'beta'))
    S.gamma1, S.gamma2 = S.eta1+S.zeta*S.xi1, S.eta2+S.zeta*S.xi2
    return S


def shift(l, m, o, h, j, beta, zeta):
    f = (beta+zeta*l)*j-zeta*m*h
    g = zeta*(m*j-o*h)
    a = av(g)/av(o)
    x = diff(np.concatenate((f-a*m, g-a*o), axis=-1), -1)
    return np.split(x, 2, axis=-1)


class Collar:
    def __init__(self, ref, end=.02, periods=2, na=24, ka=7, kt=34,
                 panels=7, deg=9, ratio=2., profile_degree=22, sweeps=4):
        self.ref = ref
        self.rad = rad = Panels(end, panels, deg, ratio)
        self.v = v = rad.s[:, None, None, None]
        self.periods, self.na, self.ka, self.kt, self.sweeps = periods, na, ka, kt, sweeps
        self.kw = np.arange(na//2+1)
        self.passband = (self.kw[None, :, None, None] <= ka)
        self.nom = grid(na)
        self.end = end
        self.S = S = compact_reference(ref, rad.s)
        self.power = power = getattr(ref, 'power', 3)
        self.F = F = ref.d*v**power
        self.nu = -power*ref.d*v**(power-1)+S.zeta*S.Q*F
        x = (1+np.cos(np.arange(33)*np.arccos(np.longdouble(-1))/32))*(end*1.12)/2
        if ref.end < x.max()-1.e-14:
            raise ValueError("Reference too short")
        prof = [ref.get(s) for s in x]
        for name in ('zeta', 'Q'):
            vals = np.array([getattr(s, name).item() for s in prof], dtype=np.longdouble)
            coeff = fft.dct(vals, type=1)[:profile_degree+1]/32
            coeff[0] *= .5
            fit = cheb.Chebyshev(np.array(coeff, dtype=float), domain=(0.,end*1.12))
            setattr(self, 'd'+name, change_series(v, fit))
            print(name, "fit err", f"{maxabs(fit(x)-vals):.2e}")
        self.P = S.zeta*S.A
        dA = Variation(S, S.Ts, rot(S.Xs), S.Tts, rot(S.Ts), True).A
        self.Pp = self.dzeta[0]*S.A+S.zeta*dA
        D1, D2, Q1, Q2 = S.rows()
        self.row1 = D1+S.zeta*Q1
        self.row2 = D2+S.zeta*Q2
        self.DY = -diff(self.row1)-rot(self.row2)
        dP, ddP = diff(self.P), diff(self.P, 2)
        V0 = Variation(S, dP, rot(self.P), ddP, rot(dP), True)
        C0 = V0.G+S.zeta*V0.A-S.zeta*dA
        V1 = Variation(S, 0*S.T, self.P, 0*S.Tt, dP, True)
        wh, wj = shift(S.l, S.m, S.o, S.gamma1, S.gamma2, S.beta, S.zeta)
        C1 = V1.G+S.zeta*V1.A+S.T*wh+S.U*wj
        self.C0, self.C1 = C0, C1
        self.omega0 = av(dot(self.DY, C0))
        self.omega2 = -av(dot(self.row2, C1))
        self.omega1 = av(dot(self.DY, C1)+dot(self.row2, C0))
        print("v", rad.bounds, "\nomega0", self.omega0.ravel()[[0,-1]],
              "omega2", self.omega2.ravel()[[0,-1]], "imag", maxabs(self.omega1))
        print("rates", np.sqrt(np.abs((self.omega0[0]+self.omega2[0]*
                        (periods*np.arange(4))**2)/ref.d)).ravel())
        self.make_preconditioner()

    def make_preconditioner(self):
        self.pre = []
        V, last = self.rad.V, self.rad.last
        for k in range(self.ka+1):
            omega = self.omega0+self.omega2*(k*self.periods)**2
            matrix = (np.diag(self.F.ravel())-self.nu.ravel()[:, None]*V
                      -(V*omega.ravel())@V)
            if k > 0:
                matrix = np.block([[matrix, self.F[0].item()*np.ones((len(V), 1))],
                                   [last[None, :], np.zeros((1, 1))]])
            self.pre.append(lu_factor(matrix))

    def alpha(self, x, order=1):
        a = fft.rfft(x, axis=1)
        a *= (self.passband*(1j*self.periods*self.kw[None,:,None,None])**order)
        return fft.irfft(a, n=self.na, axis=1)

    def filter(self, x):
        ans = self.alpha(diff(x, 0, self.kt), 0)
        # Half-turn about the x-axis with both angles reversed.
        ans = .5*(ans+np.roll(ans[:,::-1,::-1], (1,1), axis=(1,2))*np.array([1.,-1.,-1.]))
        return ans

    def row(self, y):
        return av(dot(self.DY, y)+dot(self.row2, self.alpha(y)))

    def precondition(self, values, outer, h):
        rhs = fft.rfft(values, axis=1).real[:,:,0,0]
        goal = -self.rad.last@fft.rfft(h, axis=1).real[:,:,0,0]
        goal[1] += self.na*outer/2
        answer = np.zeros_like(rhs)
        jumps = []
        for k, factor in enumerate(self.pre):
            if k:
                z = lu_solve(factor, np.r_[rhs[:, k], goal[k]])
                jumps.append(z[-1])
                answer[:,k] = z[:-1]
            else:
                answer[:,k] = lu_solve(factor, rhs[:, k])
        dh = fft.irfft(answer, n=self.na, axis=1)[:,:,None,None]
        return dh, maxabs(jumps)/self.na

    def forces(self, h, z, linear=False):
        S = self.S
        u = self.rad.integral(h)
        a = self.alpha(u)
        y = z+self.P*u
        if linear:
            t = diff(z)
            d = Variation(S, t, rot(z)+self.alpha(z), diff(z,2), rot(t)+self.alpha(t), True)
            g = d.G+S.zeta*d.A+self.C0*u+self.C1*a
            residual = self.row(z)+self.nu*u-self.F*h
            return g, residual, y
        t = diff(y)
        d = Variation(S, t, rot(y)+self.alpha(y), diff(y,2), rot(t)+self.alpha(t))
        dz = increments(self.dzeta, u)
        dq = increments(self.dQ, u)
        if self.power == 4:
            dF = self.ref.d*u*(2*self.v+u)*(self.v**2+(self.v+u)**2)
        else:
            dF = self.ref.d*u*(3*self.v*(self.v+u)+u*u)
        zeta, F = S.zeta+dz, self.F+dF
        beta = -F-zeta*(S.Q+dq)
        dzp = dz+zeta*h
        e1 = d.r+dzp*S.xi1+zeta*(1+h)*d.j
        e2 = d.p+dzp*S.xi2+zeta*(1+h)*d.q
        g1, g2 = e1, e2
        for j in range(self.sweeps):
            w, x = shift(d.l, d.m, d.o, S.gamma1+g1, S.gamma2+g2, beta, zeta)
            g1, g2 = e1+a*w, e2+a*x
        dy = (d.dn+d.t*(S.gamma1+g1)+d.u*(S.gamma2+g2)+S.T*g1+S.U*g2)
        H = av((S.v1+d.dv1)*(S.gamma2+g2)-(S.v2+d.dv2)*(S.gamma1+g1))
        residual = d.D-dF-F*h+zeta*((d.Q-dq)*(1+h)-a*H)
        return dy-self.P*h-self.Pp*u, residual, y

    def solve(self, outer=1.e-4, its=60, relax=1., linear=False, verbose=2):
        n = len(self.v)
        h = np.zeros((n, self.na, 1, 1))
        z = np.zeros((n, self.na, self.ref.n, 3))
        start = time.monotonic()
        old = 1.
        for j in range(its):
            rhs, residual, y = self.forces(h, z, linear=linear)
            rhs = self.filter(rhs)
            dz = self.rad.integral(rhs)-z
            dh, jump = self.precondition(residual+self.row(dz), outer, h)
            if j < 5 or (j+1)%verbose == 0:
                print(f"{j+1:3d} h={maxabs(h):.3e} z={maxabs(z):.3e} y={maxabs(y):.3e} "
                      f"dh={maxabs(dh):.3e} dz={maxabs(dz):.3e} jump={jump:.2e} "
                      f"res={maxabs(residual):.3e} norm={maxabs(residual/self.F):.2e} "
                      f"dt={time.monotonic()-start:.1f}", flush=True)
            if maxabs(dh) > 20 or not np.isfinite(dh).all():
                print("Iteration failed")
                sys.exit(3)
            z = z+relax*dz
            h = h+relax*dh
            old = maxabs(dh)
        self.h, self.z, self.rhs, self.outer = h, z, rhs, outer
        self.residual = residual
        self.last_change = old
        return self


def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--end', type=float, default=.018)
    parser.add_argument('--delta', type=float, default=.018)
    parser.add_argument('--a', type=float, default=1.)
    parser.add_argument('--c', type=float, default=1.e5)
    parser.add_argument('--outer', type=float, default=1.e-4)
    parser.add_argument('--periods', type=int, default=2)
    parser.add_argument('--kt', type=int, default=29)
    parser.add_argument('--ka', type=int, default=5)
    parser.add_argument('--na', type=int, default=16)
    parser.add_argument('--nt', type=int, default=96)
    parser.add_argument('--mr', type=int, default=36)
    parser.add_argument('--panels', type=int, default=6)
    parser.add_argument('--deg', type=int, default=9)
    parser.add_argument('--its', type=int, default=40)
    parser.add_argument('--ratio', type=float, default=2.)
    parser.add_argument('--relax', type=float, default=1.)
    parser.add_argument('--linear', action='store_true')
    parser.add_argument('--direct', action='store_true')
    return parser.parse_args()


def build(args):
    print(vars(args), flush=True)
    ref = (Reference if args.direct else SpectralGraph)(delta=args.delta, a=args.a, c=args.c,
                    n=args.nt, modes=args.mr).solve(args.end*1.12)
    model = Collar(ref, end=args.end, periods=args.periods, na=args.na, ka=args.ka, kt=args.kt,
                   panels=args.panels, deg=args.deg, ratio=args.ratio)
    model.solve(args.outer, args.its, args.relax, args.linear)
    return model


if __name__ == "__main__":
    model = build(get_args())
    print("Fixed count trial complete. Final correction", model.last_change)
