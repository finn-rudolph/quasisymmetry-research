"""Hopf points of the chart flow on the family of real stationary solutions (helices), and whether d(Xi4) can vanish
on the centre plane there (float exploration).  Unknowns: t, cR, cI, omF, omG, lFG, lGG (omega = 1 by scaling)."""
import sys; sys.path.insert(0, 'work')
import numpy as np, num
from num import ALL, CONST
from scipy.optimize import least_squares
np.set_printoptions(linewidth=200, precision=4, suppress=True)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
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
found = 0
for st in range(int(sys.argv[2]) if len(sys.argv) > 2 else 12):
    z0 = np.array([rng.uniform(0.5, 2), rng.normal() * 0.4, rng.normal() * 0.4, *rng.normal(size=4)])
    s1 = least_squares(res, z0, args=(False,), xtol=1e-13, ftol=1e-13)
    r = analyse(s1.x)
    if r is None or abs(r[0].real) > 1e-8 or s1.x[0] <= 0:
        continue
    hF = r[2][ALL.index("hF")].real
    s2 = least_squares(res, s1.x, args=(True,), xtol=1e-14, ftol=1e-14, max_nfev=400)
    r2 = analyse(s2.x)
    ok2 = r2 is not None and s2.x[0] > 0
    msg = ""
    if ok2:
        hF2 = r2[2][ALL.index("hF")].real
        msg = f" | then alpha->0 attempt: Re lam={r2[0].real:.1e} nu={r2[0].imag:.3f} |alpha|={abs(r2[1]):.1e} hF={hF2:.3f} t={s2.x[0]:.3f} c={s2.x[1]:.3f}{s2.x[2]:+.3f}i"
    print(f"start {st}: Hopf point  nu={r[0].imag:.3f} hF={hF:.3f} |alpha|={abs(r[1]):.3f}" + msg, flush=True)
