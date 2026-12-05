"""Fork F: denominators of the ordinary-graph coefficients used in first_exceptional.py (graded field).
Which denominator factors vanish on the exceptional fibre g = p(r) = 0 (g = 3hr-h-r-1)?"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from affine_graph import Scalars, tables, graph, sym
import sympy as sp
sc = Scalars({"kap": 0, "rho": 0})
keys = ("W30", "W31", "H30", "DH30", "H41", "H42", "DW30", "DW31", "DH41", "DH42")
t = tables("graded_review", 3, sc, keys)
_, _, out = graph(t, sc, 3, ("W30", "W31"))
r, h, c, d, g, x = sp.symbols("r h c d g x")
facs = set()
for k in keys[2:]:
    v = sym(out[2 if k == "H30" else 3][k])
    num, den = sp.fraction(sp.factor(v))
    for f, m in sp.factor_list(den)[1]:
        facs.add((k, str(f), m))
fl = sorted({(f, m) for _, f, m in facs})
print("denominator factors (factor, max multiplicity):")
allf = {}
for k, f, m in facs:
    allf[f] = max(allf.get(f, 0), m)
for f, m in sorted(allf.items()):
    e = sp.sympify(f)
    # restrict to the fibre: h = (1+r+g)/(3r-1), then g = 0, reduce mod p(r)
    on = sp.factor(sp.together(e.subs(h, (1 + r + g) / (3 * r - 1))))
    at0 = sp.factor(sp.together(on.subs(g, 0)))
    rem = sp.rem(sp.fraction(at0)[0], 2 * r**2 + 11 * r - 3, r) if at0.free_symbols & {r} else at0
    print(f, "mult", m, "| on fibre g=0:", at0, "| numerator mod p:", sp.factor(rem))
print("complete")
