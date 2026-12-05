"""Fork A (REVIEW_3): recompute the lower-interval gcds from the AT forms (critical_graph_review.txt, which the own
chart reproduced exactly at eight rates). Own code: numerators cleared by hand, gcd over Q[r] by Euclid on all
position coefficients, then on the values at d/c = 1/r."""
from pathlib import Path
import sympy as s
r, c, d, x = s.symbols("r c d x")
raw = (Path(__file__).resolve().parents[2] / "critical_graph_review.txt").read_text().splitlines()
coeffs, diag = [], []
for line in raw:
    key, sep, t = line.partition(" second ")
    if not sep or key not in ("H41", "H42", "DW30", "DW31", "DH41", "DH42"):
        continue
    f = s.sympify(t, locals={"r": r, "c": c, "d": d, "x": x})
    at = s.cancel(s.together(s.diff(f, x)))  # AT coefficient times cV, reduced
    num = s.numer(at)
    P = s.Poly(s.expand(num), c, d)
    coeffs += [s.Poly(co, r) for co in P.coeffs()]
    diag.append(s.Poly(s.numer(s.cancel(at.subs(d, c / r))).subs(c, 1), r))
def g(lst):
    out = lst[0]
    for p in lst[1:]:
        out = s.gcd(out, p)
    return s.factor(out.as_expr())
print("gcd of all position coefficients:", g(coeffs))
print("gcd along d/c = 1/r:", g(diag))
print("complete")
