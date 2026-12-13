"""M185 first test, faster rerun of scan.py (numerical, float64): Gamma_1 first, frame cap from argv.

Same mathematics as scan.py (see its docstring).  Differences: coarser grid, frames only where the
crude half-cell rotation size is below CMAX (argv[1], default 60), progress output per sheet and
line, and the curve vertices are refined in r by a vectorised secant step instead of brentq.
"""
import sys
import traceback
from pathlib import Path

import contourpy
import numpy as np
import sympy as sp
from scipy.optimize import fsolve

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan  # noqa: E402
from branches import A, r, x, D0, D1, PP, VN  # noqa: E402

CMAX = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
ORDER = [int(c) for c in sys.argv[2]] if len(sys.argv) > 2 else [1, 0]


def main():
    scan.CMAX = CMAX
    ppf = sp.lambdify((A, r, x), PP, 'numpy')
    vf = sp.lambdify((A, r, x), VN, 'numpy')
    u = np.linspace(-7, 4, 1100)
    v = np.linspace(-9, 9, 1400)
    U, Vv = np.meshgrid(u, v, indexing='ij')
    AA, RR = 1+10**U, np.sinh(Vv)
    for j in ORDER:
        D = (D0, D1)[j]
        g, fD, fF = scan.setup(D)
        print(f'\n===== Gamma_{j} ({"particular F=D0=0" if j == 0 else "quadratic F=D1=0"}), CMAX={CMAX}')
        for s in (+1, -1):
            G, X = g(AA, RR, s)
            lines = contourpy.contour_generator(U, Vv, np.ma.masked_invalid(G), name='serial').lines(0.0)
            print(f' sheet {s:+d}: {len(lines)} contour lines, {sum(len(L) >= 4 for L in lines)} with >= 4 vertices')
            sys.stdout.flush()
            for li, L in enumerate(lines):
                if len(L) < 4:
                    continue
                Av = 1+10**L[:, 0]
                rv = np.sinh(L[:, 1])
                for _ in range(3):        # secant refinement in r at fixed A, vectorised
                    h = np.maximum(1e-7, 1e-5*np.abs(rv))
                    g0 = g(Av, rv, s)[0]
                    g1 = g(Av, rv+h, s)[0]
                    with np.errstate(all='ignore'):
                        step = -g0*h/(g1-g0)
                    ok = np.isfinite(step) & (np.abs(step) < 1e-2*(1+np.abs(rv)))
                    rv = np.where(ok, rv+step, rv)
                gv, xv = g(Av, rv, s)
                ok = np.isfinite(gv) & (np.abs(gv) < 1e-9)
                if ok.sum() < 4:
                    continue
                pts = np.column_stack([Av, rv, xv])[ok]
                pp = ppf(pts[:, 0], pts[:, 1], pts[:, 2])
                vn = vf(pts[:, 0], pts[:, 1], pts[:, 2])
                fr = np.array([scan.frame(*p) for p in pts])
                zz = fr[:, 0]
                fin = np.isfinite(zz)
                print(f'-- sheet {s:+d} line {li}: {len(pts)} pts; ends (A,r,x)=({pts[0,0]:.6g},{pts[0,1]:.5g},{pts[0,2]:.4g}) '
                      f'-> ({pts[-1,0]:.6g},{pts[-1,1]:.5g},{pts[-1,2]:.4g}); A range [{pts[:,0].min():.6g},{pts[:,0].max():.4g}]')
                print(f'   pp sign changes {int(np.sum(np.diff(np.sign(pp))!=0))}, pp range [{pp.min():.3g},{pp.max():.3g}];'
                      f' V/n sign changes {int(np.sum(np.diff(np.sign(vn))!=0))};'
                      f' frames {fin.sum()}/{len(pts)}, rotation size range [{fr[:,2].min():.3g},{fr[:,2].max():.3g}]')
                if fin.sum() > 1:
                    th = fr[fin, 1]/np.pi
                    print(f'   z range [{np.nanmin(zz):.4g},{np.nanmax(zz):.4g}], theta/pi range [{th.min():.4f},{th.max():.4f}]')
                idx = np.where(fin)[0]
                for a_, b_ in zip(idx[:-1], idx[1:]):
                    if b_ != a_+1 or zz[a_]*zz[b_] >= 0:
                        continue
                    g0 = 0.5*(pts[a_]+pts[b_])

                    def eqs(w):
                        return [fF(*w), fD(*w), scan.frame(*w, full=True)[0]]
                    sol, info, ier, msg = fsolve(eqs, g0, full_output=True, xtol=1e-14)
                    zr, thr, rot = scan.frame(*sol, full=True)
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
