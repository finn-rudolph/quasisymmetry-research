"""M302 NOTES section 4 (exploratory, numerical): where does the Nelder-Mead minimum of shapevol.py sit?
Same residual as shapevol.py (base l1_0 = a0 + a.Y free, guard min|l1_0| >= g max|l1_0| on the line), for guards
g = 1e-3 (as in shapevol.py) and 1e-1 (8 Nelder-Mead starts each, maxiter 3000).
(A first version with 12 starts, 3 guards, maxiter 4000 was stopped by the 1200 s limit with no output: buffered.) Reports the best residual and min|l1_0|/max|l1_0| at the minimizer:
if the minimum only gets small as l1_0 approaches a zero on the line (h_s singular), it is a degenerate limit.
Numerical probe only (float64): not a result."""
import numpy as np
import importlib.util, os, sys, io
from scipy.optimize import minimize
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sv2", os.path.join(here, "shapevol2.py"))
src = open(os.path.join(here, "shapevol2.py")).read().split("rng = np.random.default_rng(3021)")[0]
ns = {}
exec(compile(src, "shapevol2_defs", "exec"), ns)
setup, cumint = ns['setup'], ns['cumint']


def res(params, phi, S, g):
    a0, a1, a2, b0, b1, b2, Om = params
    av, bv = np.array([a1, a2]), np.array([b1, b2])
    Y, n, h, u0, D, k, h_t = S['Y'], S['n'], S['h'], S['u0'], S['D'], S['k'], S['h_t']
    l1 = a0 + av @ Y
    ratio = np.min(np.abs(l1))/np.max(np.abs(l1))
    if ratio < g:
        return 1.0, ratio
    m0 = b0 + bv @ Y
    h_s = (h_t*m0 - Om*h*u0)/l1
    d1, _ = cumint(h*n[0]*phi, k)
    d2, _ = cumint(h*n[1]*phi, k)
    lhs = Om*h*(D @ phi) + (h_s*av[0] - h_t*bv[0])*d1 + (h_s*av[1] - h_t*bv[1])*d2
    cols = [-h_s, -h_s*Y[0], -h_s*Y[1], h_t, h_t*Y[0], h_t*Y[1], -h_s*av[0] + h_t*bv[0], -h_s*av[1] + h_t*bv[1]]
    A = np.stack(cols, axis=1).astype(complex)
    coef, *_ = np.linalg.lstsq(A, lhs, rcond=None)
    return np.linalg.norm(A @ coef - lhs)/np.linalg.norm(lhs), ratio


rng = np.random.default_rng(3023)
N = 160
cases = [(1.0, float(b)) for b in sys.argv[1:]] or [(1.0, 0.8), (1.0, 0.6)]  # optional: minor axes on the command line
for (A_, B_) in cases:
    S = setup(A_, B_, N)
    w, V = S['w'], S['V']
    T0 = S['T0']
    sel = [i for i in range(N) if abs(w[i].real) < 1e-6 and 1e-3 < w[i].imag < 6*2*np.pi/T0]
    sel.sort(key=lambda i: w[i].imag)
    for i in sel:
        phi = V[:, i]
        _, m1 = cumint(S['h']*S['n'][0]*phi, S['k'])
        _, m2 = cumint(S['h']*S['n'][1]*phi, S['k'])
        if (abs(m1) + abs(m2))/np.linalg.norm(phi)*np.sqrt(N) > 1e-8:
            continue
        out = []
        for g in (1e-3, 1e-1):
            best = (2.0, None, None)
            for start in range(8):
                x0 = np.concatenate([[3.0], rng.normal(size=2), rng.normal(size=3), [rng.normal() + 2.0]])
                r = minimize(lambda p: res(p, phi, S, g)[0], x0, method='Nelder-Mead',
                             options={'maxiter': 3000, 'xatol': 1e-8, 'fatol': 1e-10})
                if r.fun < best[0]:
                    best = (r.fun, res(r.x, phi, S, g)[1], r.x)
            out.append((g, best[0], best[1]))
        print("ellipse %.2f x %.2f mode nu = %.6f: " % (A_, B_, w[i].imag) +
              "; ".join("guard %.0e: min residual %.3e at min|l1|/max|l1| = %.2e" % o for o in out), flush=True)
