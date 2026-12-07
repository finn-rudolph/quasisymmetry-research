"""Independent float check of the periodic linear modes at the quadrupole-free helices (no linearisation formulas
used): put t = mu + eps*dt(s), q = eps*dq(s) with the mode of check_modes.py, build a, q_j, qb_j from their
definitions in BRIEF.md by spectral differentiation on a periodic grid, and evaluate item 1 and the ten q-form
rows.  If the mode solves the linearised system, every residual is O(eps^2): halving eps divides it by 4.
    python3 work/q0/eps_test.py"""
import sys, re
from fractions import Fraction
import numpy as np
sys.path.insert(0, "rows")
import qform
Qrows = qform.load("rows")
E = {}
for path, rx in (("work/q0/lin3.out", r"poly (\w+) = (.*)"), ("work/q0/lin9.out", r"(\w+) = (.*)")):
    for line in open(path).read().split("\n"):
        m = re.match(rx, line.strip())
        if m:
            E[m.group(1)] = m.group(2).rstrip(";").replace("^", "**")
sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
M = 48
def rows_resid(mu, nu, omF, lGG, mFGG, Q, Qb, eps):
    s = np.arange(M) * (2 * np.pi / nu) / M
    k = np.fft.fftfreq(M, d=1.0 / M) * nu                      # angular wavenumbers
    d = lambda f: np.fft.ifft(1j * k * np.fft.fft(f))
    lam = 1j * nu; dl = -2j
    A = 4j * mu * Q / (lam + 2j * mu); T = 2 * mu * (Q + Qb - A) / (lam - 2j * mu)
    e = np.exp(1j * nu * s)
    dt = (T * e + np.conj(T * e)).real
    q = eps * (Q * e + np.conj(Qb * e)); qb = np.conj(q)
    t = mu + eps * dt
    a = q + qb - dl * t / 2 - d(t) / (2 * t)
    sig = dl * t + 2 * (q - qb)
    hF = -mu * mu
    item1 = d(a) - (hF - a * a - 2 * dl * t * q)
    qs, qbs = [q], [qb]
    for j in range(6):
        qs.append(d(qs[-1]) - sig * qs[-1]); qbs.append(d(qbs[-1]) + sig * qbs[-1])
    consts = dict(dl=dl, hF=hF, omF=omF, omG=0.0, lFG=0.0, lGG=lGG, mFFG=0.0, mGGG=0.0, mFGG=mFGG,
                  hFF=-(1 + omF) * mu**2, lFF=-(omF**2 + lGG * mu**2 - 0.5 * mu**3 - 6 * omF + 12),
                  hFFF=2 * lGG * mu**4 - 0.5 * mu**5 + 3 * omF**2 * mu**2 - 31 * omF * mu**2 + 66 * mu**2)
    consts["mFFF"] = 2 * omF**3 - (4 * mu**3 + 18) * omF**2 + (51 * mu**3 + 108) / 2 * omF + mu**2 * lGG - mu**2 * mFGG - (73 * mu**3 + 96) / 2
    consts["hFFFF"] = 36 * mu**5 * omF**2 - 296 * mu**5 * omF - mu**4 * omF * lGG + 602.5 * mu**5 + 26 * mu**4 * lGG + 3 * mu**4 * mFGG - 4 * mu**2 * omF**2 + 26 * mu**2 * omF - 42 * mu**2
    out = {"item1": np.abs(item1).max()}
    for name in qform.ROWS:
        f = Qrows[name]; worst = 0.0
        for i in range(0, M, 6):
            pt = dict(consts, t=complex(t[i]), a=complex(a[i]))
            for j in range(7):
                pt[f"q{j}"] = complex(qs[j][i]); pt[f"qb{j}"] = complex(qbs[j][i])
            vals = [pt.get(n, 0) for n in qform.VARS]
            tot = 0j
            for ex, co in f.items():
                term = complex(co)
                for v, e_ in zip(vals, ex):
                    if e_:
                        term *= v ** e_
                tot += term
            worst = max(worst, abs(tot))
        out[name] = worst
    return out
for r in sols:
    v = {n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(names, r)}
    if v["mu"] <= 0 or v["N"] <= 0:
        continue
    mu, omF, lGG, mFGG, nu = v["mu"], v["omF"], v["lGG"], v["mFGG"], v["N"] ** 0.5
    env = dict(I=1j, lam=1j * nu, mu=mu, mui=1 / mu, omF=omF, omG=0.0, lFG=0.0, lGG=lGG, mFFG=0.0, mGGG=0.0, mFGG=mFGG, mFFF=0.0, hFFFF=0.0)
    Q, Qb = complex(eval(E["c3Qb"], {}, env)), -complex(eval(E["c3Q"], {}, env))
    n = (abs(Q)**2 + abs(Qb)**2) ** 0.5; Q, Qb = Q / n, Qb / n
    r1 = rows_resid(mu, nu, omF, lGG, mFGG, Q, Qb, 2e-3); r2 = rows_resid(mu, nu, omF, lGG, mFGG, Q, Qb, 1e-3)
    print(f"mu={mu:.6f} nu={nu:.6f}: residual(eps=2e-3)/residual(eps=1e-3) per row (4 = quadratic), and residual at eps=1e-3:")
    print("   " + "  ".join(f"{k}: {r1[k] / r2[k]:.2f} ({r2[k]:.1e})" for k in r1))
