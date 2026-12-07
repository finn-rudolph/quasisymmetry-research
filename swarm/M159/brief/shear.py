"""M159 brief: is G = (omF-4)/(16tcd) a coordinate shear eta -> eta + lam*G*a^2 of the velocity-top (h^0) layer?

For each of X89's 24 rows: take the h^0 layer, substitute omF = 4 + 16 t c d G, then eta = eta' - lam G a^2, and report
the G-degree left. Exact (sympy over Q). Usage: shear.py <rowdir>
"""
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from radial_jets import DEG, PROF, load  # noqa: E402

t, c, d, a, u, v, e, G, lam = sp.symbols("t c d a u v e G lam")
jF = PROF.index("omF")

if __name__ == "__main__":
    rows = [load(sys.argv[1], i) for i in range(24)]
    for i, R in enumerate(rows):
        f = 0
        for ex, n, den in R:
            if ex[3] + ex[4] + ex[5] + 2 * ex[6] != DEG[i]:
                continue
            assert all(x == 0 for k, x in enumerate(ex[7:]) if k != jF)
            f += sp.Rational(n, den) * t**ex[0] * c**ex[1] * d**ex[2] * a**ex[3] * u**ex[4] * v**ex[5] * e**ex[6] \
                * (4 + 16 * t * c * d * G)**ex[7 + jF]
        f = sp.expand(f * (t * c * d)**30)  # clear the Laurent positions
        best = None
        for L in (1, -1):
            g = sp.expand(f.subs(e, e - L * G * a**2))
            deg = sp.Poly(g, G).degree()
            if best is None or deg < best[1]:
                best = (L, deg)
        # general lam: coefficient of G^1 must vanish
        g = sp.expand(f.subs(e, e - lam * G * a**2))
        c1 = sp.Poly(g, G).coeff_monomial(G)
        sol = sp.solve(sp.Poly(c1, t, c, d, a, u, v, e).coeffs(), lam) if c1 != 0 else "any"
        print(f"row {i:2d}: G-degree before {sp.Poly(f, G).degree()}, after eta -> eta - lam G a^2: best lam {best[0]} "
              f"leaves G-degree {best[1]}; lam killing G^1: {sol}", flush=True)
