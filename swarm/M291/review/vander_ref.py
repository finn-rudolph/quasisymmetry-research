"""Referee check (M291 2a): sampling constants, own code. lambda_m = sigma_min(V_m)^2, V_m[i,j] = t_i^(j/2),
j in {m, m+2, ..} <= 4. Exact rational Gram matrices for m = 0 (Vandermonde in t) via fractions + numpy eig;
optimum over t1 < t2 < t3 = 1 by a dense grid (not Nelder-Mead)."""
import numpy as np
from fractions import Fraction as F
import sympy as sp

def lam(t):
    out = []
    for m in range(5):
        js = range(m, 5, 2)
        V = np.array([[ti ** (j / 2) for j in js] for ti in t], float)
        out.append(np.linalg.svd(V, compute_uv=False).min() ** 2)
    return out

for t in [(F(1, 3), F(2, 3), 1), (F(1, 4), F(1, 2), 1), (F(1, 9), F(1, 2), 1), (F(1, 10), F(2, 5), 1)]:
    tf = [float(x) for x in t]
    L = lam(tf)
    # exact m=0 Gram: entries sum t^(a+b), a,b in {0,1,2}
    G = sp.Matrix(3, 3, lambda a, b: sum(sp.Rational(x) ** (a + b) for x in t))
    ev = min(sp.re(sp.N(e, 15)) for e in G.eigenvals())
    print(t, "lambda_m:", " ".join(f"{x:.4e}" for x in L), " min", f"{min(L):.4e}", " exact m0", f"{float(ev):.6e}",
          " c_samp", f"{np.sqrt(min(L)/3):.4f}")
best = (0, None)
g = np.linspace(0, 1, 401)
for i, a in enumerate(g):
    for b in g[i + 1:-1]:
        v = min(lam((a, b, 1.0)))
        if v > best[0]:
            best = (v, (a, b))
print("grid optimum t =", best[1], "lambda_* =", f"{best[0]:.4e}", "c_samp =", f"{np.sqrt(best[0]/3):.4f}")
# also optimum without the t3 = 1 restriction is the same by scaling? lambda grows with t; t3 = 1 is the max radius.
