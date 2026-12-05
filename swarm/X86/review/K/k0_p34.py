"""Referee: K0 != 0 at the rank-one points P3 = (r,h) = (-1,0) and P4 = (0,-1) (lane engine).
Graph: pivots W30, J in (n, A), clock z (as first_points.py), rates r = r0 + e*u, h = h0 + e*s, kap free.
Order-z residual = kap*e*(a_i u + b_i s) + O(e^2) (zero at e = 0); order-z^2 residual q_i at e = 0.
H30 is replaced by its W-projection H30 - a W30 - b W31 (unrestricted covectors), whose linear part vanishes
at every rate; its order-z residual then comes from the kap*A term alone.
With delta = z*(U, S): kap*(a_i U + b_i S) + q_i = 0. Prints the rank data and the 3x3 minors."""
import sys
sys.path.insert(0, "swarm/X86")
from itertools import combinations
from affine_graph import Scalars, tables, graph, sym
from covectors import covectors
import sympy as sp

engine = sys.argv[1] if len(sys.argv) > 1 else "review"
which = sys.argv[2] if len(sys.argv) > 2 else "P3"
keys = ("W30", "J", "H30", "W31", "I", "B", "DW30", "DW31", "DH30", "H41", "H42")
e, u, s, kap, c, d, r, h = sp.symbols("e u s kap c d r h")
cf = covectors(engine)["H30"]
r0, h0 = {"P3": ("-1", "0"), "P4": ("0", "-1")}[which]
sc = Scalars({"r": f"{r0}+e*u", "h": f"{h0}+e*s", "rho": 0})
t = tables(engine, 2, sc, keys)
det, ser, out = graph(t, sc, 2, ("W30", "J"), clock=1)
print(which, "pivot det at e=0:", sp.factor(sym(det).subs(e, 0)), flush=True)
print("A1 (first A coefficient):", sp.factor(sym(ser[2][1])), flush=True)
sub = {r: sp.sympify(f"{r0}+e*u"), h: sp.sympify(f"{h0}+e*s")}
a_h, b_h = (sp.together(x.subs(sub)) for x in cf)
rows = {}
for k in keys[2:]:
    w = []
    for o in (1, 2):
        v = sym(out[o][k]) if out[o][k].n else sp.S.Zero
        if k == "H30":
            v1 = sym(out[o]["W30"]) if out[o]["W30"].n else sp.S.Zero
            v2 = sym(out[o]["W31"]) if out[o]["W31"].n else sp.S.Zero
            v = sp.together(v - a_h*v1 - b_h*v2)
        w.append(v)
    w1, w2 = w
    assert sp.simplify(w1.subs(e, 0)) == 0, (k, "order-z residual not zero at the point")
    lin = sp.factor(sp.diff(w1, e).subs(e, 0))
    q = sp.factor(w2.subs(e, 0))
    a, b = sp.factor(sp.diff(lin, u)), sp.factor(sp.diff(lin, s))
    assert sp.expand(lin - a*u - b*s) == 0
    name = "H30proj" if k == "H30" else k
    rows[name] = (a, b, q)
    print(" ", name, "| d/du:", a, "| d/ds:", b, "| z^2:", q if len(str(q)) < 400 else f"{len(str(q))} chars", flush=True)
ab = sp.Matrix([rows[k][:2] for k in rows])
print("rank of the (a, b) columns:", ab.rank(simplify=True), flush=True)
nz = 0
for i, j, k in combinations(rows, 3):
    m = sp.factor(sp.Matrix([rows[i], rows[j], rows[k]]).det())
    if m != 0:
        nz += 1
        if nz <= 8:
            print("  minor", (i, j, k), m if len(str(m)) < 500 else f"{len(str(m))} chars", flush=True)
print(" ", which, "nonzero 3x3 minors:", nz, flush=True)
print("complete")
