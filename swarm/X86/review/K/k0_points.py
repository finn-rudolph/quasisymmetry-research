"""Referee: the rank-one finite-forcing points with kappa = K0/(4-o) left free (lane engine affine_graph).
(a) (r,h) = (-1,0), (0,-1): pivots W30, J in (n, A), clock z.
(b) first factor meets second factor, 7r^2+4r+1 = 0: pivots W30, H30 in (n, A), clock z.
Prints first increments and every row's residual at orders 1 and 2 on the graph."""
import sys
sys.path.insert(0, "swarm/X86")
from affine_graph import Scalars, tables, graph, sym
from covectors import covectors
import sympy as sp

engine = sys.argv[1] if len(sys.argv) > 1 else "review"
keys = ("W30", "W31", "H30", "J", "I", "B", "DW30", "DW31", "DH30", "H41", "H42")
r, h, c, d, kap = sp.symbols("r h c d kap")
cf = covectors(engine)
for shifts, piv in [({"r": -1, "h": 0}, ("W30", "J")), ({"r": 0, "h": -1}, ("W30", "J")),
                    ({"h": "(r+1)/(3*r-1)"}, ("W30", "H30"))]:
    sc = Scalars({**shifts, "rho": 0})
    t = tables(engine, 2, sc, tuple(dict.fromkeys((*piv, *keys))))
    det, ser, out = graph(t, sc, 2, piv, clock=1)
    print("rates", shifts, "pivots", piv, "det", sym(det), flush=True)
    print("  n1, A1:", sym(ser[0][1]), "|", sym(ser[2][1]), flush=True)
    sub = {r: sp.sympify(shifts.get("r", "r")), h: sp.sympify(shifts.get("h", "h"))}
    for o in (1, 2):
        for k, p in out[o].items():
            if not p.n:
                continue
            v = sym(p)
            if "J" in piv and k == "H30":
                a, b = (sp.factor(x.subs(sub)) for x in cf["H30"])
                v = sp.factor(v - a * sym(out[o]["W30"]) - b * sym(out[o]["W31"]))
                k = "H30proj"
            if "r" not in shifts:
                num = sp.numer(sp.together(v))
                rem = sp.factor(sp.rem(sp.Poly(num, r), sp.Poly(7*r**2+4*r+1, r)).as_expr())
                print(f"  order {o} {k}: numerator mod 7r^2+4r+1 =", rem if len(str(rem)) < 600 else f"{len(str(rem))} chars", flush=True)
            else:
                print(f"  order {o} {k}:", v if len(str(v)) < 600 else f"{len(str(v))} chars", flush=True)
print("complete")
