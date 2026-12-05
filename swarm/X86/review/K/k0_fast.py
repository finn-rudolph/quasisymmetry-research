"""Referee: fast version of k0_p34.py / k0_p67.py. The e-expansion of each residual is taken inside flint
(numerator and denominator split by e-degree) and only the small coefficients go to sympy.
Usage: k0_fast.py review P3|P4|P67"""
import sys
sys.path.insert(0, "swarm/X86")
from itertools import combinations
from affine_graph import Scalars, tables, graph, sym, Rat
from covectors import covectors
import sympy as sp

engine, which = sys.argv[1], sys.argv[2]
cfg = {"P3": ({"r": "-1+e*u", "h": "0+e*s"}, ("W30", "J"), -1, 0),
       "P4": ({"r": "0+e*u", "h": "-1+e*s"}, ("W30", "J"), 0, -1),
       "P67": ({"r": "x", "h": "(x+1)/(3*x-1)+e*s"}, ("W30", "H30"), None, None)}
sub, piv, r0, h0 = cfg[which]
keys = ("W30", "J", "H30", "W31", "I", "B", "DW30", "DW31", "DH30", "H41", "H42")
sc = Scalars({**sub, "rho": 0})
t = tables(engine, 2, sc, keys)
det, ser, out = graph(t, sc, 2, piv, clock=1)
K = sc.K
ie = list(K.names()).index("e")
def split(p):
    parts = {}
    for ex, co in p.terms():
        k = ex[ie]; ex2 = list(ex); ex2[ie] = 0
        parts.setdefault(k, {})[tuple(ex2)] = co
    return {k: K.from_dict(v) for k, v in parts.items()}
Z = K.constant(0)
def at0(v):          # value at e = 0
    n, d = split(v.n), split(v.d)
    return Rat(n.get(0, Z), d.get(0, Z))
def de0(v):          # d/de at e = 0
    n, d = split(v.n), split(v.d)
    n0, n1, d0, d1 = n.get(0, Z), n.get(1, Z), d.get(0, Z), d.get(1, Z)
    return Rat(n1*d0 - n0*d1, d0*d0)
x, s, u, kap, c, d = sp.symbols("x s u kap c d")
Q = 7*x**2 + 4*x + 1
def show(v):
    e = sym(v)
    if which == "P67":
        num, den = sp.fraction(sp.together(e))
        num = sp.rem(sp.Poly(sp.expand(num), x), sp.Poly(Q, x)).as_expr()
        assert sp.gcd(sp.Poly(den, x), sp.Poly(Q, x)).degree() <= 0
        den = sp.rem(sp.Poly(sp.expand(den), x), sp.Poly(Q, x)).as_expr()
        return sp.factor(num), sp.factor(den)
    return sp.factor(e), sp.S.One
print(which, "pivot det at e=0:", show(at0(det)), flush=True)
print("A1 at e=0:", show(at0(ser[2][1])), " dA1/de:", show(de0(ser[2][1])), flush=True)
if "J" in piv:
    a_h, b_h = covectors(engine)["H30"]
    rr, hh = sp.symbols("r h")
    a0, b0 = (sc.from_expr(sp.factor(z.subs({rr: r0, hh: h0}))) for z in (a_h, b_h))
rows = {}
for k in keys:
    if k in piv:
        continue
    v1, v2 = out[1][k], out[2][k]
    name = k
    if k == "H30" and "J" in piv:   # W-projection with the covectors at the point (W30 is a pivot)
        v1 = v1 - b0*out[1]["W31"]; v2 = v2 - b0*out[2]["W31"]; name = "H30proj"
    z1 = at0(v1)
    assert not z1.n, (k, "order-z residual not zero at the point")
    lin = sp.together(sym(de0(v1)))
    q = show(at0(v2))
    if which == "P67":
        a = show(sc.from_expr(sp.factor(lin / s)))
        rows[name] = (a[0]/a[1], q[0]/q[1])
        print(" ", name, "| g-slope a:", a, "| z^2 q:", q, flush=True)
    else:
        a, b = sp.factor(sp.diff(lin, u)), sp.factor(sp.diff(lin, s))
        assert sp.expand(lin - a*u - b*s) == 0
        rows[name] = (a, b, q[0])
        print(" ", name, "| d/du:", a, "| d/ds:", b, "| z^2:", q[0], flush=True)
if which == "P67":
    nz = 0
    for i, j in combinations(rows, 2):
        m = sp.together(rows[i][0]*rows[j][1] - rows[j][0]*rows[i][1])
        num = sp.rem(sp.Poly(sp.expand(sp.numer(m)), x), sp.Poly(Q, x)).as_expr()
        if sp.expand(num) != 0:
            nz += 1
            if nz <= 6: print("  2x2 minor", (i, j), sp.factor(num), flush=True)
    print("nonzero 2x2 minors of [a | q] mod Q:", nz, flush=True)
    print("nonzero g-slopes:", [k for k, v in rows.items() if sp.expand(sp.numer(sp.together(v[0]))) != 0], flush=True)
else:
    ab = sp.Matrix([rows[k][:2] for k in rows])
    print("rank of the (a, b) columns:", ab.rank(simplify=True), flush=True)
    nz = 0
    for i, j, k in combinations(rows, 3):
        m = sp.factor(sp.Matrix([rows[i], rows[j], rows[k]]).det())
        if m != 0:
            nz += 1
            if nz <= 6: print("  minor", (i, j, k), m, flush=True)
    print("nonzero 3x3 minors:", nz, flush=True)
print("complete")
