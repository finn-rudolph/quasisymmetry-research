"""Referee: K0 != 0 at the rank-two points P1 = (r,h) = (-1,-1/3) (U=0 meets 4hr+h+r=0) and P2 = (-1/3,-1).
Graph: pivots H30, J in (n, z), clock A, lane engine affine_graph, rates r = r0 + e*u, h = h0 + e*s.
Order-A residual of each row = kap*(e-linear form in u, s) + O(e^2); order-A^2 residual at e = 0.
With delta = e*(u,s) ~ A the A^2 equations are kap*(a_i U + b_i S) + q_i = 0, U = (r-r0)/A, S = (h-h0)/A residues.
Prints the 3x3 minors of [a | b | q] over the rows (they must all vanish identically in c, d for a solution)."""
import sys
sys.path.insert(0, "swarm/X86")
from itertools import combinations
from affine_graph import Scalars, tables, graph, sym
import sympy as sp

engine = sys.argv[1] if len(sys.argv) > 1 else "review"
keys = ("H30", "J", "W30", "W31", "I", "B", "DW30", "DW31", "DH30", "H41", "H42")
e, u, s, kap, c, d = sp.symbols("e u s kap c d")
for name, (r0, h0) in (("P1", ("-1", "-1/3")), ("P2", ("-1/3", "-1"))):
    sc = Scalars({"r": f"{r0}+e*u", "h": f"{h0}+e*s", "rho": 0})
    t = tables(engine, 2, sc, keys)
    det, ser, out = graph(t, sc, 2, ("H30", "J"), clock=2)
    print(name, "pivot det at e=0:", sp.factor(sym(det).subs(e, 0)), flush=True)
    rows = {}
    for k in keys[2:]:
        w1 = sym(out[1][k]) if out[1][k].n else sp.S.Zero
        w2 = sym(out[2][k]) if out[2][k].n else sp.S.Zero
        lin = sp.factor(sp.diff(w1, e).subs(e, 0))
        assert sp.simplify(w1.subs(e, 0)) == 0, (k, "order-A residual not zero at the point")
        q = sp.factor(w2.subs(e, 0))
        a, b = sp.factor(sp.diff(lin, u)), sp.factor(sp.diff(lin, s))
        assert sp.expand(lin - a*u - b*s) == 0
        rows[k] = (a, b, q)
        print(" ", k, "| d/du:", a, "| d/ds:", b, "| A^2:", q if len(str(q)) < 400 else f"{len(str(q))} chars", flush=True)
    nz = 0
    for i, j, k in combinations(rows, 3):
        M = sp.Matrix([rows[i], rows[j], rows[k]])
        m = sp.factor(M.det())
        if m != 0:
            nz += 1
            if nz <= 6:
                print("  minor", (i, j, k), m if len(str(m)) < 500 else f"{len(str(m))} chars", flush=True)
    print(" ", name, "nonzero 3x3 minors:", nz, flush=True)
print("complete")
