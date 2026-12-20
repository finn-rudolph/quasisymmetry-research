"""M291: the explicit three-radius sampling constant (exact in the Boozer-disk setting).

On a smooth regular Cartesian Boozer disk (365e972e) write U(r,th,ph) = K(1/b)/||1/b|| = sum_j r^j U_j + R_5,
U_j = sum_{|m|<=j, m=j mod 2} u_{j,m}(ph) e^{i m th}.  On the three tori r_i = a sqrt(t_i), Parseval in th and ph:
   sum_i ||U_{<=4}(r_i)||^2 = sum_m sum_i |sum_j a^j t_i^{j/2} u_{j,m}|^2 >= lambda_m(t) sum_j a^{2j} |u_{j,m}|^2,
lambda_m = smallest eigenvalue of V_m^T V_m, (V_m)_{ij} = t_i^{j/2}, j in {|m|, |m|+2, .., 4}.
So max_i E(r_i) >= sqrt(lambda_*(t)/3) (a/L)^4 Gamma_L - M_5 a^5, Gamma_L^2 = sum_{j<=4} ||L^j U_j||^2, a <= L,
lambda_* = min_m lambda_m.  This script evaluates lambda_m exactly (sympy) for given t and maximises lambda_*
over 0 < t1 < t2 < t3 <= 1 (numerically).  Also the axis-plus-two variant (t1 = 0 allowed: the axis sample).
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/vander.py > swarm/M291/vander.txt"""
import itertools

import numpy as np
import sympy as sp
from scipy.optimize import minimize


def lam(t):
    out = {}
    for m in range(0, 5):
        js = list(range(m, 5, 2))
        V = np.array([[ti ** (j / 2) for j in js] for ti in t])
        out[m] = float(np.linalg.eigvalsh(V.T @ V).min())
    return out


def lam_exact(t):
    out = {}
    for m in range(0, 5):
        js = list(range(m, 5, 2))
        V = sp.Matrix([[sp.Rational(ti) ** sp.Rational(j, 2) for j in js] for ti in t])
        G = (V.T * V).applyfunc(sp.nsimplify)
        ev = [sp.N(e, 12) for e in G.eigenvals()]
        out[m] = min(float(sp.re(e)) for e in ev)
    return out


print("# lambda_m(t) for sample node sets (m = 0..4); lambda_* = min; c_samp = sqrt(lambda_*/3)")
for t in [(sp.Rational(1, 3), sp.Rational(2, 3), 1), (sp.Rational(1, 4), sp.Rational(1, 2), 1),
          (sp.Rational(1, 9), sp.Rational(1, 2), 1), (sp.Rational(1, 10), sp.Rational(4, 10), 1)]:
    L = lam_exact(t)
    ls = min(L.values())
    print(f"t = {tuple(str(x) for x in t)}: " + " ".join(f"m{m}={v:.4e}" for m, v in L.items()) +
          f"  lambda_*={ls:.4e}  c_samp={np.sqrt(ls/3):.4e}  limiting block m={min(L, key=L.get)}")


def neg(z):
    t = np.sort(1 / (1 + np.exp(-np.asarray(z))))
    t[-1] = 1.0
    return -min(lam(t).values())


best = None
for start in itertools.product([-2.0, -0.5, 1.0], [-1.0, 0.5, 2.0], [3.0]):
    r = minimize(neg, np.array(start), method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-14, maxiter=4000))
    if best is None or r.fun < best.fun:
        best = r
t = np.sort(1 / (1 + np.exp(-best.x)))
t[-1] = 1.0
L = lam(t)
print(f"\n# best nodes with t3 = 1: t = {np.round(t, 4)}  lambda_* = {min(L.values()):.4e}  "
      f"c_samp = {np.sqrt(min(L.values())/3):.4e}  blocks: " + " ".join(f"m{m}={v:.3e}" for m, v in L.items()))
# axis plus two: m=0 block uses the axis value (r=0) as one row
for t2 in [(0.0, 0.5, 1.0), (0.0, 0.4, 1.0), (0.0, 0.6, 1.0)]:
    L = lam(t2)
    print(f"axis+two t = {t2}: lambda_* = {min(L.values()):.4e}  c_samp = {np.sqrt(min(L.values())/3):.4e}  " +
          " ".join(f"m{m}={v:.3e}" for m, v in L.items()))
