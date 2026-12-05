"""Referee: third-order K0 test at P3 = (-1,0) / P4 = (0,-1) (lane engine; pivots W30, J; clock z; kap free).
Rates r = r0 + e*u, h = h0 + e*s; every coefficient is a polynomial in (e*u, e*s), so c_{o,k} below is a form
of degree k in (u, s). With delta = z*(U,S) + z^2*(U2,S2) the residual of row i at order z^o collects
c_{1,o-1}(U,S) + c_{2,o-2}(U,S) + ... ; the correction (U2,S2) enters at z^3 only through c_{1,1}, which vanishes
for every row except H30proj (k0_fast_p3.txt). Second order: H30proj gives one linear relation L(U,S) = 0.
Third order: for every other row E_i(U,S) = c_{1,2} + c_{2,1} + c_{3,0} = 0. Eliminate with L."""
import sys
sys.path.insert(0, "swarm/X86")
from itertools import combinations
from affine_graph import Scalars, tables, graph, sym, Rat
from covectors import covectors
import sympy as sp

engine, which = sys.argv[1], sys.argv[2]
r0, h0 = {"P3": (-1, 0), "P4": (0, -1)}[which]
keys = ("W30", "J", "H30", "W31", "I", "B", "DW30", "DW31", "DH30", "H41", "H42")
sc = Scalars({"r": f"{r0}+e*u", "h": f"{h0}+e*s", "rho": 0})
t = tables(engine, 3, sc, keys)
det, ser, out = graph(t, sc, 3, ("W30", "J"), clock=1)
K = sc.K
ie = list(K.names()).index("e")
Z0 = K.constant(0)
def split(p):
    parts = {}
    for ex, co in p.terms():
        k = ex[ie]; ex2 = list(ex); ex2[ie] = 0
        parts.setdefault(k, {})[tuple(ex2)] = co
    return {k: K.from_dict(v) for k, v in parts.items()}
def series(v, kmax):
    N, D = split(v.n), split(v.d)
    D0 = D.get(0, Z0)
    cs = []
    for k in range(kmax + 1):
        acc = N.get(k, Z0)
        for j in range(k):
            acc = acc - cs[j].n * D.get(k - j, Z0) * (D0 ** (k - 1 - j)) if False else acc
        cs.append(None)
    # exact rational recursion: c_k = (N_k - sum_{j<k} c_j D_{k-j}) / D0
    cs = []
    for k in range(kmax + 1):
        val = Rat(N.get(k, Z0), K.constant(1))
        for j in range(k):
            val = val - cs[j] * Rat(D.get(k - j, Z0), K.constant(1))
        cs.append(val / Rat(D0, K.constant(1)))
    return cs
u, s, U, S, kap, c, d = sp.symbols("u s U S kap c d")
a_h, b_h = covectors(engine)["H30"]
rr, hh = sp.symbols("r h")
b0 = sc.from_expr(sp.factor(b_h.subs({rr: r0, hh: h0})))
def form(v):
    e = sym(v) if v.n else sp.S.Zero
    return sp.expand(e.subs({u: U, s: S}))
res = {}
for k in keys:
    if k in ("W30", "J"):
        continue
    v = {o: out[o][k] for o in (1, 2, 3)}
    name = k
    if k == "H30":
        v = {o: v[o] - b0 * out[o]["W31"] for o in v}
        name = "H30proj"
    c = {(o, j): form(x) for o in (1, 2, 3) for j, x in enumerate(series(v[o], 3 - o))}
    res[name] = c
    print(name, "c11 =", sp.factor(c[1, 1]), "| c20 =", sp.factor(c[2, 0]), flush=True)
L = sp.together(res["H30proj"][1, 1] + res["H30proj"][2, 0])
print("second-order relation L(U,S) =", sp.factor(L), flush=True)
sol = sp.solve(sp.numer(L), U)
assert len(sol) == 1
Usol = sol[0]
eqs = {}
for name, c in res.items():
    if name == "H30proj":
        continue
    assert c[1, 1] == 0 and c[2, 0] == 0, name
    E = sp.together(c[1, 2] + c[2, 1] + c[3, 0])
    En = sp.factor(sp.numer(sp.together(E.subs(U, Usol))))
    eqs[name] = En
    print(name, "third order after L:", En if len(str(En)) < 700 else f"{len(str(En))} chars", flush=True)
nonzero = {k: v for k, v in eqs.items() if v != 0}
print("rows with a nonzero third-order equation:", list(nonzero), flush=True)
for i, j in combinations(nonzero, 2):
    pi, pj = sp.Poly(nonzero[i], S), sp.Poly(nonzero[j], S)
    if pi.degree() <= 0 or pj.degree() <= 0:
        print("  ", i, j, "degrees", pi.degree(), pj.degree(), flush=True)
        continue
    R = sp.factor(sp.resultant(pi.as_expr(), pj.as_expr(), S))
    print("  resultant in S", (i, j), R if len(str(R)) < 700 else f"{len(str(R))} chars", flush=True)
print("complete")
