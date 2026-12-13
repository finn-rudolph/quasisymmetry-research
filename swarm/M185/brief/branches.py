"""M185 first test (float64, numerical only).

Trace the real P5 curves at nonzero pressure slope on the M23 geometry
    K = A + sqrt(A^2-1) cos(2 n l),  sigma = Dk/(n k),  tau = I2 - n/K,
in the variables (A, r = I2/n, x = n^2), A > 1, x > 0:
    particular branch  Gamma_0: F = D0 = 0,
    quadratic branch   Gamma_1: F = D1 = 0 (with V != 0),
using F, D0, D1 exactly as in swarm/X164/slope.py (M23 F4/n, D4/n and the X164 shift).

For each point, integrate the X164/X158 frame system over half an intrinsic period
(t = n l in [0, pi/2]) and report
    z     = Y(pi/2) . (u1 x u2)    (coplanarity of the two extremal normal lines,
                                     u1 = U(0), u2 = -V(pi/2); Y is n times displacement)
    theta = angle between u1 and u2 in [0, pi]  (one cell rotates by 2 theta about u1 x u2)
    sep   = signed distance between the lines in physical length (z/|u1 x u2|/n).
A closing multiple exists iff the lines meet (sep = 0, nonparallel) and theta/pi is
rational, or the lines coincide (X151 periodic.md, M23 section 8).

Prints the branches, every sign change of z with a refined root, and the angles there.
"""
import sys
import traceback

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve

A, r, x = sp.symbols('A r x')


def polys():
    o = sp.symbols('o', positive=True)
    i = r*o
    F = (A**2-1)*(12*A*r**4*o**4+4*A*r**2*o**4-8*r**3*o**4
                  + 8*r**2*o**2-2*o**2)-3*A+8*r
    D0 = (72*A**5*i**6-72*A**4*i**5*o-36*A**4*i**4+48*A**4*i**2*o**2
          - 144*A**3*i**6-10*A**3*i**2-24*A**3*o**2+144*A**2*i**5*o
          - 60*A**2*i**4+144*A**2*i**3/o-6*A**2*i**2*o**2
          + 114*A**2*i*o+5*A**2+72*A*i**6-72*A*i**3*o+10*A*i**2
          - 56*A*i/o-21*A*o**2-72*i**5*o+72*i**4-72*i**3/o-18*i**2*o**2)
    D1 = D0+12*A**2*(2*A*i**2-1)*(3*A*i**2-1)
    pp = o**2*((A**2-1)*r**2*o**2+2*r-A/2)
    V = (1-2*A*i**2)/4          # V/n
    out = []
    for e in (F, D0, D1, pp, V):
        e = sp.expand(e)
        e = sp.expand(e.subs(o, sp.sqrt(x)))
        assert not e.has(o), e
        out.append(e)
    return out


F, D0, D1, PP, VN = polys()


def frame(Aval, rval, xval):
    n = np.sqrt(xval)
    a, b = np.sqrt((Aval+1)/2), np.sqrt((Aval-1)/2)
    c, d = (a+b)/n, (a-b)/n

    def rhs(t, y):
        T, U, V = y[0:3], y[3:6], y[6:9]
        ct, st = np.cos(t), np.sin(t)
        return np.concatenate([c*ct*U-d*st*V, -c*ct*T+rval*V, d*st*T-rval*U, T])

    y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3)])
    sol = solve_ivp(rhs, (0, np.pi/2), y0, method='DOP853', rtol=1e-12, atol=1e-13)
    y = sol.y[:, -1]
    T, U, V, Y = y[0:3], y[3:6], y[6:9], y[9:12]
    u1 = np.array([0., 1., 0.])     # U(0) in the initial frame
    u2 = -V
    cr = np.cross(u1, u2)
    z = float(Y @ cr)
    theta = float(np.arccos(np.clip(u1 @ u2, -1, 1)))
    s = np.linalg.norm(cr)
    sep = z/s/n if s > 1e-14 else np.nan
    orth = np.abs(np.array([T, U, V]) @ np.array([T, U, V]).T - np.eye(3)).max()
    return z, theta, sep, orth


def main():
    # Validation at M23's reported coplanar points on F4 = D4 = 0 (CLAIM there).
    for (Av, I2, nu, ang) in [(1.5694991569, 0.3608938253, 0.7200682861, 0.2858197287),
                              (2.8830015231, 0.2740596437, 0.4409837858, 0.6557252128)]:
        rv, xv = I2/nu, nu**2
        f = [float(e.subs({A: Av, r: rv, x: xv})) for e in (F, D0)]
        z, th, sep, orth = frame(Av, rv, xv)
        print(f'M23 point A={Av} r={rv:.10f} x={xv:.10f}: F={f[0]:.2e} D0={f[1]:.2e} '
              f'z={z:.3e} theta/pi={th/np.pi:.10f} (M23 {ang}) orth={orth:.1e}')
    sys.stdout.flush()

    Fx = sp.Poly(F, x)
    print('deg_x F', Fx.degree(), ' deg_x D0', sp.Poly(D0, x).degree(), ' deg_x D1', sp.Poly(D1, x).degree())
    for name, D in (('Gamma_0 (particular, F=D0=0)', D0), ('Gamma_1 (quadratic, F=D1=0)', D1)):
        R = sp.Poly(sp.factor(sp.resultant(F, D, x)), A, r)
        fac = sp.factor_list(R.as_expr())
        print('\n==', name)
        print('resultant_x factors (degrees in A, r):',
              [(sp.Poly(g, A, r).degree(A), sp.Poly(g, A, r).degree(r), m) for g, m in fac[1]])
        Rmain = sp.Mul(*[g for g, m in fac[1] if g.has(r) and g.has(A)])
        Rr = sp.Poly(Rmain, r)
        coeffs = [sp.lambdify(A, cf, 'numpy') for cf in Rr.all_coeffs()]
        Ff = sp.lambdify((A, r, x), F, 'numpy')
        Df = sp.lambdify((A, r, x), D, 'numpy')
        Fxc = [sp.lambdify((A, r), cf, 'numpy') for cf in Fx.all_coeffs()]
        ppf = sp.lambdify((A, r, x), PP, 'numpy')
        vf = sp.lambdify((A, r, x), VN, 'numpy')

        def points(Av):
            cs = np.array([float(c(Av)) for c in coeffs])
            rts = np.roots(cs)
            res = []
            for rv in rts:
                if abs(rv.imag) > 1e-7*max(1, abs(rv)):
                    continue
                rv = rv.real
                q = np.array([float(c(Av, rv)) for c in Fxc])
                for xv in np.roots(q):
                    if abs(xv.imag) > 1e-7*max(1, abs(xv)):
                        continue
                    xv = xv.real
                    sc = 1+abs(xv)**3*(1+abs(rv))**6
                    if abs(Df(Av, rv, xv)) < 1e-6*sc*(1+Av)**6 and xv > 0:
                        res.append((rv, xv))
            return res

        grid = np.concatenate([1+np.logspace(-6, 0, 500, endpoint=False),
                               np.linspace(2, 12, 600, endpoint=False),
                               np.logspace(np.log10(12), 3, 200)])
        rows = []
        for Av in grid:
            for rv, xv in points(Av):
                z, th, sep, orth = frame(Av, rv, xv)
                rows.append((Av, rv, xv, z, th, sep, float(ppf(Av, rv, xv)), float(vf(Av, rv, xv)), orth))
        rows = np.array(rows)
        print('points', len(rows), ' max orth err', rows[:, 8].max() if len(rows) else None)
        # Group by number of positive-x points per A, and chain greedily by nearest (r, log x).
        branches = []
        prevA = None
        for Av in grid:
            cur = rows[rows[:, 0] == Av]
            for row in cur:
                best, bd = None, 1e9
                for br in branches:
                    last = br[-1]
                    if last[0] != prevA:
                        continue
                    dd = abs(last[1]-row[1])+abs(np.log(last[2])-np.log(row[2]))
                    if dd < bd:
                        best, bd = br, dd
                if best is not None and bd < 0.2 and best[-1][0] != Av:
                    best.append(row)
                else:
                    branches.append([row])
            prevA = Av
        for k, br in enumerate(branches):
            br = np.array(br)
            if len(br) < 2:
                continue
            print(f'-- branch {k}: {len(br)} pts, A in [{br[0,0]:.6g}, {br[-1,0]:.6g}], '
                  f'r in [{br[:,1].min():.4g}, {br[:,1].max():.4g}], x in [{br[:,2].min():.4g}, {br[:,2].max():.4g}]')
            print(f'   z range [{br[:,3].min():.4g}, {br[:,3].max():.4g}], theta/pi range '
                  f'[{br[:,4].min()/np.pi:.4f}, {br[:,4].max()/np.pi:.4f}], pp sign changes '
                  f'{int(np.sum(np.diff(np.sign(br[:,6]))!=0))}, V/n range [{br[:,7].min():.3g},{br[:,7].max():.3g}]')
            for j in (0, len(br)//4, len(br)//2, 3*len(br)//4, len(br)-1):
                a_, r_, x_, z_, t_, s_, p_, v_, _ = br[j]
                print(f'     A={a_:.6g} r={r_:.6g} x={x_:.6g} z={z_:.4g} theta/pi={t_/np.pi:.5f} sep={s_:.4g} pp={p_:.4g}')
            sc = np.where(np.diff(np.sign(br[:, 3])) != 0)[0]
            for j in sc:
                # refine: solve F = D = z = 0 near the bracket
                g0 = 0.5*(br[j, :3]+br[j+1, :3])

                def eqs(v):
                    Av, rv, xv = v
                    return [Ff(Av, rv, xv), Df(Av, rv, xv), frame(Av, rv, xv)[0]]
                sol, info, ier, msg = fsolve(eqs, g0, full_output=True, xtol=1e-13)
                Av, rv, xv = sol
                z, th, sep, orth = frame(Av, rv, xv)
                res = eqs(sol)
                print(f'   ** z sign change between A={br[j,0]:.6g} and {br[j+1,0]:.6g}: refined '
                      f'A={Av:.12f} r={rv:.12f} x={xv:.12f} res={np.abs(res).max():.1e} ier={ier} '
                      f'theta/pi={th/np.pi:.12f} pp={float(ppf(Av,rv,xv)):.6g} V/n={float(vf(Av,rv,xv)):.6g}')
            sys.stdout.flush()


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
