"""Many-period leading-order problem (proof.md section 9), linearized at the helical solution.

Unknowns: phi = sum_m a_m I_m(k r) e^{i m th} / I_|m|(k r0)  (m = M-P .. M+P, complex),
          h   = Re sum_{m=1..P} h_m (w/r0)^m                 (harmonic, the conjugate of <Phi_2>),
          Gamma: r(th) = r0 + sum_{l=1..P} (p_l cos l th + q_l sin l th),
          beta(th) = M th + sum_{l=1..P} (u_l cos l th + v_l sin l th),
          constants c2, c3, c4.
Conditions on Gamma (collocation):
  (1) phi = e^{i beta}                                   first-order strength, single harmonic
  (2) psi := (2/k) J[phi] + h = c2                       Gamma invariant under the second-order flow
  (3) beta_tau d_nu psi = c3                             uniform motion in the Boozer label (infinite return)
  (4) |grad phi|^2 + kappa x = c4                        period average of the strength (second order); kappa = 1/R~
At kappa = 0 the helical solution a_M = 1 on the circle r = r0 solves (1)-(4).
Output: singular values of the Jacobian there (finite differences), the kernel, and whether the curvature forcing
d/dkappa is in the range.  Then a nonlinear solve at small kappa.  Float64.
Usage: manyper.py M r0 P [kappa]   or   manyper.py scan      (k = 1)
"""
import sys
import numpy as np
from scipy.special import iv
from scipy.optimize import least_squares

K = 1.0


class Prob:
    def __init__(self, M, r0, P, NB=None):
        self.M, self.r0, self.P = M, r0, P
        self.NB = NB or (4 * P + 4)
        self.th = 2 * np.pi * np.arange(self.NB) / self.NB
        self.m = np.arange(M - P, M + P + 1)
        self.l = np.arange(1, P + 1)
        self.C = np.cos(self.l[None, :] * self.th[:, None])
        self.S = np.sin(self.l[None, :] * self.th[:, None])
        self.n = 2 * (2 * P + 1) + 6 * P + 3

    def base(self):
        x = np.zeros(self.n)
        x[2 * self.P] = 1.0  # Re a_M
        x[-3:] = self.consts(x)
        return x

    def unpack(self, x):
        P = self.P
        na = 2 * (2 * P + 1)
        a = x[0:na:2] + 1j * x[1:na:2]
        hm = x[na:na + 2 * P:2] + 1j * x[na + 1:na + 2 * P:2]
        g = x[na + 2 * P:na + 4 * P]
        b = x[na + 4 * P:na + 6 * P]
        return a, hm, g[:P], g[P:], b[:P], b[P:], x[-3:]

    def fields_at(self, x, r, th):
        """phi, psi = (2/k) J + h, d_w psi and |grad phi|^2 at the points r e^{i th}."""
        a, hm, p, q, u, v, c = self.unpack(x)
        m, l, r0 = self.m, self.l, self.r0
        nrm = iv(np.abs(m), K * r0)[None, :]

        def part(s, pw):
            B = iv((m + s)[None, :], K * r[:, None]) * np.exp(1j * (m + s)[None, :] * th[:, None])
            return ((K / 2.0) ** pw * B / nrm) @ a

        f, fw, fb, fww, fbb = part(0, 0), part(-1, 1), part(1, 1), part(-2, 2), part(2, 2)
        J = abs(fw) ** 2 - abs(fb) ** 2
        Jw = fww * np.conj(fw) + (K * K / 4) * fw * np.conj(f) - (K * K / 4) * f * np.conj(fb) - fb * np.conj(fbb)
        w = r * np.exp(1j * th)
        h = ((w[:, None] / r0) ** l[None, :] @ hm).real
        hw = 0.5 * ((l[None, :] * w[:, None] ** (l[None, :] - 1) / r0 ** l[None, :]) @ hm)
        return f, (2.0 / K) * J + h, (2.0 / K) * Jw + hw, 2.0 * (abs(fw) ** 2 + abs(fb) ** 2)

    def quantities(self, x):
        M, r0, P, th, l = self.M, self.r0, self.P, self.th, self.l
        a, hm, p, q, u, v, c = self.unpack(x)
        r = r0 + self.C @ p + self.S @ q
        rp = -(self.S * l[None, :]) @ p + (self.C * l[None, :]) @ q
        beta = M * th + self.C @ u + self.S @ v
        betap = M - (self.S * l[None, :]) @ u + (self.C * l[None, :]) @ v
        f, psi, psiw, grad2 = self.fields_at(x, r, th)
        gp = (rp + 1j * r) * np.exp(1j * th)
        sp = abs(gp)
        nu = -1j * gp / sp
        dnu = 2.0 * (nu * psiw).real
        return f, beta, psi, betap / sp * dnu, grad2, r * np.cos(th)

    def fdtest(self, rng):
        """Finite-difference test of d_w psi and of |grad phi|^2 at a random state."""
        x = self.base() + 0.1 * rng.normal(size=self.n)
        r = self.r0 * (0.5 + 0.5 * rng.random(7))
        th = 2 * np.pi * rng.random(7)
        f, psi, psiw, g2 = self.fields_at(x, r, th)
        w = r * np.exp(1j * th)
        d = 1e-5

        def at(ww):
            return self.fields_at(x, abs(ww), np.angle(ww))

        px = (at(w + d)[1] - at(w - d)[1]) / (2 * d)
        py = (at(w + 1j * d)[1] - at(w - 1j * d)[1]) / (2 * d)
        fx = (at(w + d)[0] - at(w - d)[0]) / (2 * d)
        fy = (at(w + 1j * d)[0] - at(w - 1j * d)[0]) / (2 * d)
        e1 = abs(0.5 * (px - 1j * py) - psiw).max() / abs(psiw).max()
        e2 = abs(abs(fx) ** 2 + abs(fy) ** 2 - g2).max() / abs(g2).max()
        return e1, e2

    def consts(self, x):
        f, beta, psi, q3, g2, xx = self.quantities(x)
        return np.array([psi.mean(), q3.mean(), g2.mean()])

    def res(self, x, kappa=0.0):
        f, beta, psi, q3, g2, xx = self.quantities(x)
        c = x[-3:]
        d1 = f - np.exp(1j * beta)
        return np.concatenate([d1.real, d1.imag, psi - c[0], q3 - c[1], g2 + kappa * xx - c[2]])

    def jac(self, x, kappa=0.0, eps=1e-6):
        Jm = np.zeros((5 * self.NB, self.n))
        for i in range(self.n):
            e = np.zeros(self.n)
            e[i] = eps
            Jm[:, i] = (self.res(x + e, kappa) - self.res(x - e, kappa)) / (2 * eps)
        return Jm


def describe(P_, v, tag):
    a, hm, p, q, u, vv, c = P_.unpack(v)
    M, P = P_.M, P_.P
    big = [(int(P_.m[i]), complex(np.round(a[i], 5))) for i in range(len(a)) if abs(a[i]) > 1e-6 * max(1e-30, abs(v).max())]
    print(f"   {tag}: a_m: {big}")
    for nm, arr in (("h_m", hm), ("r cos", p), ("r sin", q), ("beta cos", u), ("beta sin", vv)):
        nz = [(int(i + 1), complex(np.round(arr[i], 5)) if np.iscomplexobj(arr) else float(np.round(arr[i], 5)))
              for i in range(P) if abs(arr[i]) > 1e-6 * max(1e-30, abs(v).max())]
        print(f"      {nm}: {nz}")
    print(f"      constants: {np.round(c, 6)}")


def modecols(Q, p):
    P = Q.P
    na = 2 * (2 * P + 1)
    return [2 * (P - p), 2 * (P - p) + 1, 2 * (P + p), 2 * (P + p) + 1, na + 2 * (p - 1), na + 2 * (p - 1) + 1,
            na + 2 * P + p - 1, na + 3 * P + p - 1, na + 4 * P + p - 1, na + 5 * P + p - 1]


def analyse(M, r0, P, verbose=True):
    Q = Prob(M, r0, P)
    x0 = Q.base()
    Jm = Q.jac(x0)
    NB = Q.NB
    f = np.zeros(5 * NB)
    f[4 * NB:] = r0 * np.cos(Q.th)
    out = []
    for p in range(1, min(P, 4) + 1):
        B = Jm[:, modecols(Q, p)]
        sv = np.linalg.svd(B, compute_uv=False)
        out.append(sv)
    B1 = Jm[:, modecols(Q, 1)]
    d1, *_ = np.linalg.lstsq(B1, -f, rcond=1e-7)
    rr = B1 @ d1 + f
    parts = [np.linalg.norm(rr[:2 * NB]), np.linalg.norm(rr[2 * NB:3 * NB]), np.linalg.norm(rr[3 * NB:4 * NB]),
             np.linalg.norm(rr[4 * NB:])]
    ratio = np.linalg.norm(rr) / np.linalg.norm(f)
    if verbose:
        print(f"M={M} k r0={K * r0} P={P}: residual of the helical solution {abs(Q.res(x0)).max():.1e}")
        for p, sv in enumerate(out, start=1):
            print(f"   mode {p}: 10 real unknowns, singular values " + " ".join(f"{t:.2e}" for t in sv))
        print(f"   curvature forcing (mode 1 of condition 4): remainder / |f| = {ratio:.4f}; remainder split over "
              f"conditions 1..4: " + " ".join(f"{t / np.linalg.norm(f):.4f}" for t in parts))
    return Q, x0, Jm, f, ratio, out


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        rng = np.random.default_rng(1)
        e1, e2 = Prob(2, 1.0, 5).fdtest(rng)
        print(f"finite-difference test of the residual ingredients: d_w psi rel. error {e1:.1e}, |grad phi|^2 rel. error {e2:.1e}")
        for (M, r0, P) in ((1, 1.0, 4), (1, 1.0, 6), (1, 1.0, 9), (2, 1.0, 6), (2, 1.0, 9)):
            analyse(M, r0, P)
        print("scan in k r0: remainder / |f| of the curvature forcing, and the smallest singular value of modes 2, 3, 4 "
              "relative to the largest of that mode (P = 6)")
        for M in (1, 2, 3):
            for r0 in (0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0):
                Q, x0, Jm, f, ratio, out = analyse(M, r0, 6, verbose=False)
                k1 = int((out[0] < 1e-6 * out[0][0]).sum())
                print(f"   M={M} k r0={r0:5.2f}: remainder/|f| = {ratio:.4f}; kernel of mode 1: {k1}; "
                      + " ".join(f"{sv[-1] / sv[0]:.2e}" for sv in out[1:]))
        sys.exit(0)
    M, r0, P = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    kappa = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
    Q, x0, Jm, f, ratio, out = analyse(M, r0, P)
    U, s, Vt = np.linalg.svd(Jm, full_matrices=False)
    nker = int((s < 1e-6 * s[0]).sum())
    print(f"  full Jacobian: unknowns {Q.n}, equations {5 * Q.NB}; smallest singular values "
          + " ".join(f"{t:.3e}" for t in s[-5:]) + f"; largest {s[0]:.3e}; kernel dimension {nker}")
    for i in range(nker):
        describe(Q, Vt[-1 - i], f"kernel vector {i + 1}")
    na = 2 * (2 * P + 1)
    for comp, name in ((0, 'x'), (1, 'y')):
        t = np.zeros(Q.n)
        if comp == 0:
            t[na + 2 * P] = 1.0               # r: cos th
            t[na + 4 * P + P] = M / r0        # beta: sin th
        else:
            t[na + 2 * P + P] = 1.0           # r: sin th
            t[na + 4 * P] = -M / r0           # beta: -cos th
        Jr = Jm[:2 * Q.NB]
        t[:na] = np.linalg.lstsq(Jr[:, :na], -Jr @ t, rcond=None)[0]
        print(f"  translation in {name}: |J t| = {np.linalg.norm(Jm @ t):.2e} (|t| = {np.linalg.norm(t):.2e})")
    d, *_ = np.linalg.lstsq(Jm, -f, rcond=1e-7)
    xs = x0 + kappa * d
    sol = least_squares(lambda z: Q.res(z, kappa), xs, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    print(f"  nonlinear least squares at kappa={kappa}: max residual {abs(sol.fun).max():.2e} (start "
          f"{abs(Q.res(xs, kappa)).max():.2e}; kappa r0 = {kappa * r0:.2e}), nfev {sol.nfev}, status {sol.status}; "
          f"|x - helical| = {np.linalg.norm(sol.x - x0):.3e}")
    sol0 = least_squares(lambda z: Q.res(z, 0.0), x0 + 0.01 * np.random.default_rng(3).normal(size=Q.n), method='lm',
                         xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    print(f"  control, kappa=0 from a random start near the helical solution: max residual {abs(sol0.fun).max():.2e}, "
          f"nfev {sol0.nfev}, status {sol0.status}")
