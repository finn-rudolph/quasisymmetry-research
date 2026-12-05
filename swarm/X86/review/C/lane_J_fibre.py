"""Referee check: the z^2 coefficient of J on the lane's first-factor graph (W30, projected H30, W31/z), r free.
Uses the lane's own tables (frozen or physical engine) and chart helpers; only adds J to the evaluated rows."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import sympy as sp
from affine_graph import Scalars, sym
from kappa_chart import row_tables, reduce_rows, jets, leading

engine = sys.argv[1]
r, c, d, kap, e = sp.symbols("r c d kap e")
h0 = (r + 1) / (3 * r - 1)
sc = Scalars({"h": h0 + e})
keys = ("W30", "W31", "H30", "H41", "H42")
tab = row_tables(engine, 3, sc, keys)
tab.update(row_tables(engine, 2, sc, ("J",)))
reduce_rows(tab, sc, ("H30", "H41", "H42"))
t = jets(tab, sc, 3)
wn, bn = t["W30"][(1, 0, 0, 0)], t["W31"][(1, 0, 0, 0)]
n1 = -t["W30"][(0, 1, 0, 0)] / wn
ser = [{1: n1}, {1: sc.O}, {}, {}]
coef = lambda key, k: leading(sc, t[key], ser, k)
print("J order-1 coefficient", sym(coef("J", 1)), flush=True)
qa = coef("PH30", 2)
ser[2][2] = -qa / t["PH30"][(0, 0, 1, 0)]
rw, rb = coef("W30", 2), coef("W31", 2)
ser[3][1] = sc.O
ew, eb = coef("W30", 2) - rw, coef("W31", 2) - rb
det = wn * eb - bn * ew
ser[0][2], ser[3][1] = (ew * rb - eb * rw) / det, (bn * rw - wn * rb) / det
for key in ("W30", "W31", "PH30", "PH41", "PH42", "H30"):
    assert not coef(key, 2).n, key
jz2 = coef("J", 2)
print("J order-2 coefficient on the graph", sym(jz2), flush=True)
num, den = sp.fraction(sym(jz2))
p = 2 * r * r + 11 * r - 3
print("J z^2 mod p: num", sp.factor(sp.rem(sp.expand(num), p, r)), "den", sp.factor(sp.rem(sp.expand(den), p, r)))
print("complete")
