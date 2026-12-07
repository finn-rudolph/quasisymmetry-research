"""Hopf points of the chart flow on the family of real stationary solutions (helices), and whether d(Xi4) can vanish
on the centre plane there (float exploration).  Unknowns: t, cR, cI, omF, omG, lFG, lGG (omega = 1 by scaling)."""
import sys; sys.path.insert(0, 'work')
import numpy as np, num
from num import ALL, CONST
from scipy.optimize import least_squares
np.set_printoptions(linewidth=200, precision=4, suppress=True)
om = 1.0
def stationary(z):
    t, cR, cI, omF, omG, lFG, lGG = z
    c = cR + 1j * cI; d = np.conj(c); tau = om * t - 2 * cI; dl = -2j * om; a = c + d + 1j * om * t
    cs = dict.fromkeys(CONST, 0.0)
    cs.update(dl=dl, omF=omF, omG=omG, lFG=lFG, lGG=lGG, hF=a * a + 2 * dl * t * c)
    x = num.pack([t, c, d, a, 2j * tau, -2j * tau, 0], cs)
    for nm, f in (("hFF", num.FIELD[4]), ("lFF", num.FIELD[6])):
        i = ALL.index(nm); f0 = f(x); x[i] = 1; f1 = f(x); x[i] = -f0 / (f1 - f0)
    return x, tau
def analyse(z):
    x, tau = stationary(z)
    J = np.array([num.chartgrad(f, x) for f in num.FIELD])
    ev, vec = np.linalg.eig(J)
    cand = [k for k in range(7) if ev[k].imag > 1e-3]            # upper member of each complex pair
    if not cand:
        return None
    k = min(cand, key=lambda k: abs(ev[k].real))
    v = vec[:, k] / np.linalg.norm(vec[:, k])
    g = num.chartgrad(num.ROWS[0], x)
    alpha = (g @ v) / np.linalg.norm(g)
    return ev[k], alpha, x, tau, ev
def res(z, with_alpha):
    r = analyse(z)
    if r is None:
        return np.array([10.0, 10.0, 10.0])[: 3 if with_alpha else 1]
    lam, alpha = r[0], r[1]
    return np.array([lam.real, alpha.real, alpha.imag]) if with_alpha else np.array([lam.real])
