"""M185 first test (float64; numerical CLAIM-level only).

Real P5 curves at nonzero pressure slope on the common M23 geometry
    K = A + sqrt(A^2-1) cos(2 n l),  tau = I2 - n/K,  sigma = Dk/(n k),
variables (A, r = I2/n, x = n^2), A > 1, x > 0 (n > 0 by reflection):
    Gamma_0 (particular):  F = D0 = 0
    Gamma_1 (quadratic):   F = D1 = 0, V = n(1 - 2 A r^2 x)/4 != 0
(F, D0, D1 exactly as in swarm/X164/slope.py and swarm/M23/theorem.md section 7).

F = B^2 x (alpha x + beta) + gamma with B^2 = A^2-1, so x = x_pm(A, r) explicitly and each curve is
the zero set of D_j(A, r, x_pm(A, r)) in the (A, r) plane.  We contour it on the grid
u = log10(A-1) in [-7, 4], v = asinh(r) in [-9, 9], refine every contour vertex by Newton in r,
and along the curve evaluate the half-cell frame (X164 controls.md system, t = n l in [0, pi/2]):
    z     = Y(pi/2) . (U(0) x (-V(pi/2)))    coplanarity of the two extremal normal lines
    theta = angle(U(0), -V(pi/2))            one cell = rotation by 2 theta (if the lines meet)
    rot   = total frame rotation over the half cell (integral of |omega| dt)
Every sign change of z is refined by solving F = D_j = z = 0.
"""
import sys
import traceback
from pathlib import Path

import contourpy
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from branches import A, r, x, F, D0, D1, PP, VN  # noqa: E402

CMAX = 400.0      # skip frames whose half-cell rotation is too large for a quick float scan


def frame(Av, rv, xv, full=False):
    n = np.sqrt(xv)
    a, b = np.sqrt((Av+1)/2), np.sqrt((Av-1)/2)
    c, d = (a+b)/n, (a-b)/n
    rot = (c+d)/2*np.pi/2+abs(rv)*np.pi/2      # crude size of the half-cell rotation
    if rot > CMAX and not full:
        return np.nan, np.nan, rot

    def rhs(t, y):
        T, U, V = y[0:3], y[3:6], y[6:9]
        ct, st = np.cos(t), np.sin(t)
        return np.concatenate([c*ct*U-d*st*V, -c*ct*T+rv*V, d*st*T-rv*U, T])

    y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3)])
    sol = solve_ivp(rhs, (0, np.pi/2), y0, method='DOP853', rtol=1e-12, atol=1e-13)
    y = sol.y[:, -1]
    V, Y = y[6:9], y[9:12]
    u1 = np.array([0., 1., 0.])
    u2 = -V
    z = float(Y @ np.cross(u1, u2))
    theta = float(np.arccos(np.clip(u1 @ u2, -1, 1)))
    return z, theta, rot


def setup(D):
    al = sp.Poly(F, x).coeff_monomial(x**2)
    be = sp.Poly(F, x).coeff_monomial(x)
    ga = sp.Poly(F, x).coeff_monomial(1)
    fal, fbe, fga = (sp.lambdify((A, r), e, 'numpy') for e in (al, be, ga))
    terms = sp.Add.make_args(sp.expand(D))
    fD = sp.lambdify((A, r, x), D, 'numpy')
    fS = sp.lambdify((A, r, x), sum(sp.Abs(t) for t in terms), 'numpy')
    fF = sp.lambdify((A, r, x), F, 'numpy')

    def xroots(Av, rv, s):
        a_, b_, g_ = fal(Av, rv), fbe(Av, rv), fga(Av, rv)
        disc = b_*b_-4*a_*g_
        with np.errstate(all='ignore'):
            sq = np.sqrt(disc)
            # stable quadratic formula
            q = -0.5*(b_+np.sign(b_)*sq)
            x1, x2 = q/a_, g_/q
        return np.where(s > 0, np.maximum(x1, x2), np.minimum(x1, x2)), disc

    def g(Av, rv, s):
        xv, disc = xroots(Av, rv, s)
        with np.errstate(all='ignore'):
            val = fD(Av, rv, xv)/fS(Av, rv, xv)
        bad = ~(disc >= 0) | ~(xv > 0) | ~np.isfinite(val)
        return np.where(bad, np.nan, val), xv
    return g, fD, fF


def main():
    ppf = sp.lambdify((A, r, x), PP, 'numpy')
    vf = sp.lambdify((A, r, x), VN, 'numpy')
    u = np.linspace(-7, 4, 1400)
    v = np.linspace(-9, 9, 1800)
    U, Vv = np.meshgrid(u, v, indexing='ij')
    AA, RR = 1+10**U, np.sinh(Vv)
    allpts = {}
    for j, D in ((0, D0), (1, D1)):
        g, fD, fF = setup(D)
        print(f'\n===== Gamma_{j} ({"particular F=D0=0" if j == 0 else "quadratic F=D1=0"})')
        for s in (+1, -1):
            G, X = g(AA, RR, s)
            gen = contourpy.contour_generator(U, Vv, np.ma.masked_invalid(G), name='serial')
            lines = gen.lines(0.0)
            for li, L in enumerate(lines):
                if len(L) < 4:
                    continue
                pts = []
                for (uu, vv) in L:
                    Av, rv0 = 1+10**uu, np.sinh(vv)
                    # refine r at fixed A
                    try:
                        h = max(1e-6, 1e-3*abs(rv0))
                        f = lambda q: g(np.array(Av), np.array(q), s)[0]
                        fa_, fb_ = f(rv0-h), f(rv0+h)
                        if np.isfinite(fa_) and np.isfinite(fb_) and fa_*fb_ < 0:
                            rv = brentq(lambda q: float(f(q)), rv0-h, rv0+h, xtol=1e-15)
                        else:
                            rv = rv0
                    except Exception:
                        rv = rv0
                    xv = float(g(np.array(Av), np.array(rv), s)[1])
                    res = abs(fD(Av, rv, xv))
                    pts.append((Av, rv, xv))
                pts = np.array(pts)
                # drop contour artefacts along mask edges: require small scaled D residual
                gv = np.array([float(g(np.array(p[0]), np.array(p[1]), s)[0]) for p in pts])
                ok = np.isfinite(gv) & (np.abs(gv) < 1e-6)
                if ok.sum() < 4:
                    continue
                pts = pts[ok]
                pp = ppf(pts[:, 0], pts[:, 1], pts[:, 2])
                vn = vf(pts[:, 0], pts[:, 1], pts[:, 2])
                fr = np.array([frame(*p) for p in pts])
                key = (j, s, li)
                allpts[key] = (pts, pp, vn, fr)
                zz = fr[:, 0]
                fin = np.isfinite(zz)
                print(f'-- sheet {s:+d} line {li}: {len(pts)} pts; ends (A,r,x)=({pts[0,0]:.6g},{pts[0,1]:.5g},{pts[0,2]:.4g}) '
                      f'-> ({pts[-1,0]:.6g},{pts[-1,1]:.5g},{pts[-1,2]:.4g})')
                print(f'   pp sign changes {int(np.sum(np.diff(np.sign(pp))!=0))}, pp range [{pp.min():.3g},{pp.max():.3g}];'
                      f' V/n sign changes {int(np.sum(np.diff(np.sign(vn))!=0))};'
                      f' frames computed {fin.sum()}/{len(pts)}, half-cell rotation size range [{fr[:,2].min():.3g},{fr[:,2].max():.3g}]')
                if fin.sum() > 1:
                    th = fr[fin, 1]/np.pi
                    print(f'   z range [{np.nanmin(zz):.4g},{np.nanmax(zz):.4g}], theta/pi range [{th.min():.4f},{th.max():.4f}]')
                idx = np.where(fin)[0]
                for a_, b_ in zip(idx[:-1], idx[1:]):
                    if b_ != a_+1 or zz[a_]*zz[b_] >= 0:
                        continue
                    g0 = 0.5*(pts[a_]+pts[b_])

                    def eqs(w):
                        return [fF(*w), fD(*w), frame(*w, full=True)[0]]
                    sol, info, ier, msg = fsolve(eqs, g0, full_output=True, xtol=1e-14)
                    zr, thr, rot = frame(*sol, full=True)
                    print(f'   ** coplanar: A={sol[0]:.12f} r={sol[1]:.12f} x={sol[2]:.12f} '
                          f'|res|={np.abs(eqs(sol)).max():.1e} ier={ier} theta/pi={thr/np.pi:.12f} '
                          f'pp={float(ppf(*sol)):.6g} V/n={float(vf(*sol)):.6g} rot={rot:.3g}')
                sys.stdout.flush()


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
