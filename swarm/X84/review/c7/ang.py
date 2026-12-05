"""c7 (late check of X84 REVIEW_3 verdict 5 (f1), Addendum 1, Addendum 3): own s -> 0 angular polynomials on the
stationary conic, with c, d, V kept symbolic, in both orientations. Engine: review/c6/free.py (Frozen 'weighted',
all 13 profiles and o symbolic, K0 = (4 - o) k / c via glob_k), rows from review/eng.py. No lane code.

Reflected orientation: the stationary position is d (the raw rows receive the internal jets swapped) and the field
uses the actual c - d in Hs; the class below is free.Frozen.__init__ with these two changes.
Effective rows (as review/c6/angular_own.py): z <- W31 (unit pivot); W = W30, H = H30, B = d H41, B2 = d H42,
Z = (field of z - E Z)/d, derivatives along the graph field.
Angular substitution: L = s, A = a s / c, T = j s / (c^2 V), F = V s f, P = w s; lowest s power kept, c, d, V symbolic.
Output: ang_<orient>.pkl (the angular polynomial at c = d = V = 1, as strings), and a check that the c, d, V
dependence is a monomial factor only.
Usage: ang.py order [reflect]
"""
import pickle
import sys
import time
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "c6"))
from free import Frozen, PROF  # noqa: E402

T0 = time.time()


def log(*a):
    print(*a, f"[{time.time() - T0:.0f}s]", flush=True)


class FrozenR(Frozen):
    """free.Frozen('weighted', glob_k=True) with an orientation flag (copy of its __init__, two changes marked)."""

    def __init__(self, order, reflect):
        from own_lib import TR  # noqa: F401
        self.reflect = reflect
        sym = PROF + ["o"]
        params = sym + ["k", "Y", "Y3"]
        small = {"L": 1, "A": 1, "T": 1, "F": 1, "P": 1, "z": 2}
        self.kind = "weighted"
        self.r = r = TR(["c", "d", "V"], small, params, order)
        g = r.g
        self.pv = {p: g[p] for p in PROF + ["o"]}
        self.o = self.pv["o"]
        self.pv["lFG"] = r.red(((4 - self.o) * g["k"] * g["ic"] - self.o * self.pv["omG"]) / 2)
        self.glob_k = True
        c, d, V, P, z, A, T, L = (g[s] for s in ("c", "d", "V", "P", "z", "A", "T", "L"))
        F = g["F"]
        self.Fx = F
        b, hF = self.pv["b"], self.pv["hF"]
        sgn = -1 if reflect else 1  # CHANGE 1: actual c - d
        self.Hs = r.red(hF + 2 * sgn * b * T * (c - d) - b * b * T * T)
        self.field = {}
        self.put("c", P)
        self.put("d", V)
        self.put("P", z)
        self.put("T", 2 * T * (L * T * (c + d) - A))
        self.put("A", -A * A + L * L * T * T * self.Hs)
        self.put("L", 2 * L * (A - L * T * (c + d)))
        self.put("F", r.red(-2 * L * T * (c + d) * F + 2 * (4 - self.o) * A * T * L * L * self.Hs))
        self.put("V", g["Y"])
        self.put("z", g["Y3"])
        self.laurent = {}
        self.cache = {}
        self.jets = self.make_jets(3)
        C3 = self.convert("C3")
        self.EV, self.pivC3 = self.solve_lin(C3, "Y")
        self.put("V", self.EV)
        self.jets = self.make_jets(3)
        W11 = self.convert("W11")
        self.Ez, self.pivW11 = self.solve_lin(W11, "Y3")
        self.put("z", self.Ez)
        self.jets = self.make_jets(7)
        assert self.convert("C3") == 0 and self.convert("W11") == 0

    def make_jets(self, kmax):
        jets = Frozen.make_jets(self, kmax)
        if self.reflect:  # CHANGE 2: the raw rows' c is the internal d and vice versa
            jets = {("d" if k[0] == "c" else "c") + k[1:]: v for k, v in jets.items()}
        return jets


order = int(sys.argv[1]) if len(sys.argv) > 1 else 5
reflect = len(sys.argv) > 2 and sys.argv[2] == "reflect"
orient = "reflect" if reflect else "plain"
ch = FrozenR(order, reflect)
r = ch.r
g = r.g
log(orient, "built; C3, W11 pivots", ch.pivC3, ch.pivW11)
W31 = ch.row("W31")
piv = r.part(r.subs(W31.derivative("z"), {k: r.zero for k in r.small}), 0)
ipiv = r.inv_monomial(piv)
log("W31 z pivot", piv)
Z = r.zero
for _ in range(order + 3):
    res = r.subs(W31, {"z": Z})
    if res == 0:
        break
    Z = r.red(Z - r.low(res)[1] * ipiv)
assert r.subs(W31, {"z": Z}) == 0
gfield = {k: r.subs(v, {"z": Z}) for k, v in ch.field.items() if k != "z"}


def Eg(f):
    return ch.E(f, gfield)


def eff(k):
    return r.subs(ch.row(k), {"z": Z})


rows = {"W": eff("W30"), "H": eff("H30"), "B": r.red(g["d"] * eff("H41")), "B2": r.red(g["d"] * eff("H42")),
        "H43": eff("H43"), "H44": eff("H44")}
rows["Z"] = r.red(g["id"] * (r.subs(ch.field["z"], {"z": Z}) - Eg(Z)))
for k in ("W", "H", "B", "B2"):
    rows["D" + k] = Eg(rows[k])
rows["DZ"] = Eg(rows["Z"])
log("effective rows built")

a, j, f, w, o, k, s = sp.symbols("a j f w o k s")
c, d, V = sp.symbols("c d V")
SUB = {"L": s, "A": a * s / c, "T": j * s / (c ** 2 * V), "F": V * s * f, "P": w * s,
       "c": c, "ic": 1 / c, "d": d, "id": 1 / d, "V": V, "iV": 1 / V, "o": o, "k": k}


def to_sym(part):
    out = 0
    for e, cf in part.terms():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm, x in zip(r.names, e):
            if x:
                t *= SUB.get(nm, sp.Symbol(nm)) ** x
        out += t
    return sp.expand(out)


ang, info = {}, {}
for kk, v in rows.items():
    wt, part = r.low(v)
    if wt is None or wt > order:
        log(kk, "beyond order")
        continue
    e = to_sym(part)
    e = sp.expand(e / s ** wt)
    assert not e.has(s), kk
    e1 = sp.expand(e.subs({c: 1, d: 1, V: 1}))
    mono = sp.factor(sp.cancel(e / e1)) if e1 != 0 else None
    free_ok = mono is not None and not (mono.free_symbols & {a, j, f, w, o, k})
    extra = sorted(str(x) for x in e1.free_symbols - {a, j, f, w, o, k})
    ang[kk] = str(e1)
    info[kk] = (wt, str(mono), free_ok, extra)
    log(kk, "lowest weight", wt, "| c,d,V enter only as the factor", mono, ":", free_ok, "| other symbols", extra)
(HERE / f"ang_{orient}.pkl").write_bytes(pickle.dumps({"ang": ang, "info": info}))
log("complete")
