"""M146 referee: independent check of Lemma 4.1 and Proposition C (result.md Sec. 4).

Field and rows from the X88 referee's engine swarm/X88/review/own.py (own derivation from the raw rows, all constants
symbolic); own grading code and own solve of the ray equations in sympy (Groebner bases over Q), no lane file.
Grading: t, c, d, a, u, v: 1; ti, ci, di: -1; e: 2.
(1) every component of D raises the degree by <= 1; its degree-raising part has no constant except dl, and only as
    dl*t (checked by t -> T/dl);
(2) for every row the top part, after t -> T/dl and times dl^nu, is T^nu c d P with P free of every constant;
(3) Prop. C: the ray equations F(X) = mu (T, c, d, a, u, v, 2 eta) on T c d != 0 have no solution with mu = 0, the
    solutions with mu = 1 are finite, and P_0 does not vanish at any of them.
Usage: SW_CORES=4-13 swarm/sw run M146 swarm/M146/review/propC_own.py
"""
import sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402
import sympy as sp  # noqa: E402

t0 = time.time()
fld = own.Field({p: None for p in own.PROF}, None)
W = {"t": 1, "c": 1, "d": 1, "a": 1, "u": 1, "v": 1, "ti": -1, "ci": -1, "di": -1, "e": 2}
I = {n: i for i, n in enumerate(own.NAMES)}
CONST = ("dl", "G", "P1", "P2", *own.PROF)
T, c, d, a, u, v, e = sp.symbols("T c d a u v e")
DL = sp.Symbol("dl")


def deg(ex):
    return sum(W[k] * ex[I[k]] for k in W)


def top(f):
    terms = list(zip(f.monoms(), f.coeffs()))
    N = max(deg(ex) for ex, _ in terms)
    return N, [(ex, co) for ex, co in terms if deg(ex) == N]


def to_sp_T(terms):
    """top terms -> sympy in (T, c, d, a, u, v, e, constants), t = T/dl."""
    out = 0
    for ex, co in terms:
        m = sp.Rational(int(co.p), int(co.q))
        m *= (T / DL) ** (ex[I["t"]] - ex[I["ti"]]) * c ** (ex[I["c"]] - ex[I["ci"]]) * d ** (ex[I["d"]] - ex[I["di"]])
        m *= a ** ex[I["a"]] * u ** ex[I["u"]] * v ** ex[I["v"]] * e ** ex[I["e"]]
        for k in CONST:
            if ex[I[k]]:
                m *= sp.Symbol(k) ** ex[I[k]]
        out += m
    return sp.expand(out)


ok = True
Ftop = {}
for k, wk in (("t", 1), ("c", 1), ("d", 1), ("a", 1), ("u", 1), ("v", 1), ("e", 2)):
    N, tt = top(fld.base_field[k])
    f = to_sp_T(tt)
    if k == "t":
        f = sp.expand(f * DL)          # D(dl t) = dl D t
    consts = sorted(str(s) for s in f.free_symbols if str(s) in CONST)
    print("D%s: degree %d (coordinate degree %d); top part constants after t = T/dl: %s" % (k, N, wk, consts))
    ok &= N <= wk + 1 and consts == []
    Ftop[k] = f
print("(1) field: degree raised by <= 1, top part constant-free in (T, c, d, a, u, v, e):", ok, flush=True)

fld.jets(6)
env = fld.jenv()
NU = (2, 1, 0, 3, 2, 1, 0, -1)
P = []
ok2 = True
for i, name in enumerate(own.ROWS):
    m, f = own.section_value(fld.rows[name], env, "_W" in name)
    if name == "L4_H03":
        f = own.norm(6 * f)
    N, tt = top(f)
    g = sp.expand(to_sp_T(tt) * DL ** NU[i] / (T ** NU[i] * c * d))
    consts = sorted(str(s) for s in g.free_symbols if str(s) in CONST)
    num, den = sp.fraction(sp.together(g))
    poly_ok = den.free_symbols == set()
    print("R%d: degree %d; top/(dl^-nu T^nu c d) polynomial: %s; constants in it: %s; terms %d (%.1fs)"
          % (i, N, poly_ok, consts, len(sp.Add.make_args(g)), time.time() - t0), flush=True)
    ok2 &= poly_ok and consts == []
    P.append(g)
print("(2) rows: top parts = dl^-nu T^nu c d P_l with P_l constant-free:", ok2)
print("    P_0: eta^2 coefficient", sp.Poly(P[0], e).coeff_monomial(e ** 2))

# (3) the ray equations; T c d != 0, so F_T/T, F_c/c, F_d/d are linear in a, u, v; F_u - F_v is linear in e
mu, w = sp.symbols("mu w")
wts = {"t": T, "c": c, "d": d, "a": a, "u": u, "v": v, "e": 2 * e}
eq = {k: sp.expand(Ftop[k] - mu * wts[k]) for k in ("t", "c", "d", "a", "u", "v", "e")}
lin = {}
for k, x in (("t", T), ("c", c), ("d", d)):
    q, r = sp.div(eq[k], x, a, u, v, e, T, c, d, mu)
    assert r == 0
    lin[k] = sp.expand(q)
sol = sp.solve([lin["t"], lin["c"], lin["d"]], [a, u, v], dict=True)
assert len(sol) == 1
sol = sol[0]
print("(3) from F_T, F_c, F_d (divided by T, c, d):", {str(k): sp.factor(vv) for k, vv in sol.items()})
duv = sp.expand((eq["u"] - eq["v"]).subs(sol))
assert sp.degree(duv, e) == 1
es = sp.solve(duv, e)[0]
print("    from F_u - F_v: 2 eta =", sp.factor(2 * es))
sol[e] = es
rest = [sp.factor(sp.numer(sp.together(eq[k].subs(sol)))) for k in ("a", "u", "e")]
for muv in (0, 1):
    sys_ = [sp.expand(r.subs(mu, muv)) for r in rest] + [w * T * c * d - 1]
    G = sp.groebner(sys_, w, T, c, d, order="lex")
    print("    mu = %d: Groebner basis of the remaining equations with w T c d = 1 (lex w > T > c > d):" % muv)
    for g in G.exprs:
        print("       ", sp.factor(g))
    if muv == 0:
        print("    mu = 0: unit ideal:", G.exprs == [1])
    else:
        sols = sp.solve(G.exprs, [w, T, c, d], dict=True)
        print("    mu = 1: %d solutions" % len(sols))
        allnz = True
        for s in sols:
            full = {k: sp.simplify(vv.subs(s).subs(mu, 1)) for k, vv in sol.items()}
            full.update(s)
            val = sp.simplify(sp.expand(P[0].subs(full)))
            allnz &= (val != 0)
            print("       T = %s, c = %s, d = %s:  P_0 = %s" % (sp.simplify(s[T]), sp.simplify(s[c]), sp.simplify(s[d]),
                  sp.nsimplify(val)))
        G0 = sp.groebner([g for g in G.exprs] + [sp.expand(P[0].subs(sol).subs(mu, 1))], w, T, c, d, order="grevlex")
        print("    mu = 1, P_0 added: unit ideal:", G0.exprs == [1], "; P_0 nonzero at every ray solution:", allnz)
print("done %.1fs" % (time.time() - t0))
