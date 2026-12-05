"""Referee (X86 session 2): independent cubic test on the first factor g = 3hr - h - r - 1 = 0 at K0 != 0.

Rows: fork E's physical engine review/E/own_phys.py (raw eng.py rows of X84's referee, physical E = tD, all
small variables of weight 1, Laurent part of H30 returned separately). Nothing from the lane's chart code
(affine_graph, kappa_chart, kappa_physical) or from fork F's own_fin is imported. Written for this review:
  - full H30 = reg + P/T with P the Laurent numerator; J = (3 E(H30 full) + W31)/A with E the physical
    derivative, E(P/T) = (E P - 2 lam P)/T since E T = 2 lam T;
  - T = w A^2/(F_b + n), w = 4 - omF, U = (1+r)/16, V = (1+h)/16, h = (1+r)/(3r-1) + eps;
  - lFG = ((4 - omF) kap - omF omG)/2, so kap = K0/(4 - omF);
  - the six RAW rows W30, W31, H30, J, H41, H42 (no covector projection) are solved order by order in z with
    n = n1 z + n2 z^2 + n3 z^3, A = a1 z + a2 z^2 + a3 z^3, eps = e1 z + e2 z^2, r symbolic (free tangential
    rate). At each order the unknowns enter linearly; solve with a pivot minor that is a unit at the target point,
    print the residuals of the other rows: zero at orders 1, 2 identically in r, then the order-3 residuals.
Weights: n, z, A, eps all 1 (A ~ z is allowed; a1 = 0 comes out).

usage: own_cubic.py <profiles: rand<seed> | sym> <target: P3 | P4 | P89> [c d]   (c d: rational positions, optional)
"""
import random
import sys
import time
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E"))
import sympy as sp  # noqa: E402
from sympy import QQ  # noqa: E402
from sympy.polys.rings import ring  # noqa: E402
from own_phys import build  # noqa: E402

mode, target = sys.argv[1], sys.argv[2]
t0 = time.time()
R, rows, laur, E = build(order=4, verbose=False)
g = R.g
print("engine built", round(time.time() - t0, 1), "s", flush=True)

PROFS = ["b", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
rs, cs, ds, ks = sp.symbols("r c d kap")
fsyms = [rs, ks]
ARGS = [a for a in sys.argv if not a.startswith("piv=")]
if len(ARGS) <= 3:
    fsyms += [cs, ds]
if mode == "sym":
    fsyms += [sp.Symbol(p) for p in PROFS]
K = QQ.frac_field(*fsyms)
Kg = {str(s): K.convert(s) for s in fsyms}
r, kap = Kg["r"], Kg["kap"]
if len(ARGS) > 3:
    c, d = K.convert(sp.Rational(ARGS[3])), K.convert(sp.Rational(ARGS[4]))
else:
    c, d = Kg["c"], Kg["d"]
if mode == "sym":
    pv = {p: Kg[p] for p in PROFS}
else:
    rnd = random.Random(int(mode[4:]))
    pv = {p: K.convert(sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 5))) for p in PROFS}
    if pv["omF"] == K.convert(4):
        pv["omF"] = K.convert(sp.Rational(7, 3))
print("profiles", {k: str(v) for k, v in pv.items()}, flush=True)
o = pv["omF"]
w = 4 - o
pv["lFG"] = ((4 - o) * kap - o * pv["omG"]) / 2

S, n, z, A, eps, T = ring("n z A eps T", K)
hstar = (1 + r) / (3 * r - 1)
U = S((1 + r) / 16)
V = S((1 + hstar) / 16) + eps / 16
Fbs = (1 - r * hstar) / 16                 # F_b on the first factor (element of K)
Fb_full = S(Fbs) - S(r) * eps / 16         # F_b = (1 - r h)/16
assert (U + V - 16 * U * V) == Fb_full

lam = R.red(g["T"] * (g["c"] + g["d"]) - g["A"])
P = laur["H30"]
X = R.red(E(P) - 2 * lam * P)            # E(P/T) = X/T
EH = E(rows["H30"])
print("Laurent numerator of H30:", P, flush=True)
MAXW = 3


from sympy.polys.rings import ring as _ring  # noqa: E402
P0names = ["r", "kap", "c", "ic", "d", "id"] + (PROFS if mode == "sym" else [])
P0, *P0g = _ring(",".join(P0names), QQ)
P0g = dict(zip(P0names, P0g))
if len(ARGS) > 3:
    cval, dval = sp.Rational(ARGS[3]), sp.Rational(ARGS[4])
    img0 = {"c": P0(cval), "ic": P0(1 / cval), "d": P0(dval), "id": P0(1 / dval)}
else:
    img0 = {k: P0g[k] for k in ("c", "ic", "d", "id")}
if mode == "sym":
    pv0 = {p: P0g[p] for p in PROFS}
else:
    pv0 = {p: P0(K.to_sympy(v)) for p, v in pv.items() if p != "lFG"}
pv0["lFG"] = ((4 - pv0["omF"]) * P0g["kap"] - pv0["omF"] * pv0["omG"]) * QQ(1, 2)
img0.update(pv0)
img0["U"] = (1 + P0g["r"]) * QQ(1, 16)
sub_back = {sp.Symbol("ic"): 1 / cs, sp.Symbol("id"): 1 / ds}


def p0_to_K(p):
    ex = p.as_expr()
    if len(ARGS) <= 3:
        ex = ex.xreplace(sub_back)
    return K.from_sympy(sp.together(ex))


def to_S(f, maxw, tinv=False):
    """ring element -> element of S = K[n, z, A, eps, T]; terms whose (n,z,A,T) weight after T -> A^2 (and the
    division by T when tinv) exceeds maxw are dropped (V only adds eps, which has positive weight)."""
    groups = {}
    names = R.names
    ix = {nm: names.index(nm) for nm in ("n", "z", "A", "T", "V", "D2s", "C3s")}
    pw = {}
    for e, co in f.terms():
        i, j, a, t, v = (int(e[ix[k]]) for k in ("n", "z", "A", "T", "V"))
        assert e[ix["D2s"]] == 0 and e[ix["C3s"]] == 0
        if i + j + a + 2 * (t - (1 if tinv else 0)) > maxw:
            continue
        coef = P0(QQ(int(co.p), int(co.q)))
        for nm, k in zip(names, e):
            k = int(k)
            if k and nm not in ("n", "z", "A", "T", "V"):
                if (nm, k) not in pw:
                    pw[(nm, k)] = img0[nm] ** k
                coef = coef * pw[(nm, k)]
        key = (i, j, a, t, v)
        groups[key] = groups.get(key, P0(0)) + coef
    out = S(0)
    Vp = {}
    for (i, j, a, t, v), p in groups.items():
        if not p:
            continue
        if v not in Vp:
            Vp[v] = V ** v
        out += S(p0_to_K(p)) * n**i * z**j * A**a * T**t * Vp[v]
    return out


def weight(m):
    i, j, a, k, t = m
    return i + j + a + k + 2 * t


def subT(f, divA=0, maxw=MAXW, tinv=False):
    """T -> w A^2/(Fb + n) (or T^-1 when tinv: f is the numerator of f/T). Then divide by A^divA. Truncate."""
    out = S(0)
    base = Fb_full + n
    for m, co in f.terms():
        i, j, a, k, t = m
        tt = t - (1 if tinv else 0)
        if i + j + a + k + 2 * tt - divA > maxw:
            continue
        mono = S(co) * n**i * z**j * eps**k
        if tt > 0:
            # (Fb* + (n - r eps/16))^(-tt) expanded to the needed weight
            q = n - S(r) * eps / 16
            ser = S(0)
            for p in range(0, maxw + 1):
                ser += S(K.convert(sp.binomial(-tt, p)) * Fbs ** (-tt - p)) * q**p
            factor = S(w ** tt) * ser
        elif tt == 0:
            factor = S(1)
        else:
            assert tt == -1
            factor = base * S(1 / w)
        apow = a + 2 * tt - divA
        assert apow >= 0, ("negative A power", m)
        out += mono * factor * A**apow
    return S({mm: cc for mm, cc in out.terms() if mm[4] == 0 and mm[0] + mm[1] + mm[2] + mm[3] <= maxw})


tabs = {}
for kk in ("W30", "W31", "H41", "H42"):
    tabs[kk] = subT(to_S(rows[kk], MAXW))
tabs["H30"] = subT(to_S(rows["H30"], MAXW)) + subT(to_S(P, MAXW, tinv=True), tinv=True)
Jnum = subT(3 * to_S(EH, MAXW + 1) + to_S(rows["W31"], MAXW + 1), maxw=MAXW + 1) + \
    subT(3 * to_S(X, MAXW + 1, tinv=True), tinv=True, maxw=MAXW + 1)
assert all(m[2] >= 1 for m, cc in Jnum.terms()), "J numerator not divisible by A"
tabs["J"] = S({(i, j, a - 1, k, t): cc for (i, j, a, k, t), cc in Jnum.terms() if i + j + a - 1 + k <= MAXW})
print("tables built", round(time.time() - t0, 1), "s;", {kk: len(v) for kk, v in tabs.items()}, flush=True)
ROWS = ["W30", "W31", "H30", "J", "H41", "H42"]
for kk in ROWS:
    assert tabs[kk].coeff(1) == 0, ("constant term", kk)

# linear coefficient of A in H30 at eps = 0: print (Laurent part -(4/3) kap Fb plus regular part)
for kk in ROWS:
    print(kk, "linear coefficients (n, z, A) at eps=0:",
          [sp.factor(K.to_sympy(tabs[kk].coeff(x))) for x in (n, z, A)], flush=True)

Z, n1, n2, n3, a1, a2, a3, e1, e2 = ring("Z n1 n2 n3 a1 a2 a3 e1 e2", K)[1:]
S2 = Z.ring
nser = n1 * Z + n2 * Z**2 + n3 * Z**3
Aser = a1 * Z + a2 * Z**2 + a3 * Z**3
eser = e1 * Z + e2 * Z**2


def trunc(f, k=3):
    return S2({m: cc for m, cc in f.terms() if m[0] <= k})


pows = {}


def pw(name, base, k):
    if (name, k) not in pows:
        pows[(name, k)] = S2(1) if k == 0 else trunc(pw(name, base, k - 1) * base)
    return pows[(name, k)]


ztab = {}
for kk in ROWS:
    tot = S2(0)
    for (i, j, a, k, t), cc in tabs[kk].terms():
        tot += trunc(S2(cc) * pw("n", nser, i) * Z**j * pw("A", Aser, a) * pw("e", eser, k))
    ztab[kk] = [S2({(0,) + tuple(m[1:]): cc for m, cc in tot.terms() if m[0] == p}) for p in range(4)]
    assert ztab[kk][0] == 0
print("z expansion", round(time.time() - t0, 1), "s", flush=True)
VARS = dict(zip(("n1", "n2", "n3", "a1", "a2", "a3", "e1", "e2"), S2.gens[1:]))
pfib = sp.Poly(2 * rs**2 + 11 * rs - 3, rs)


def unit_at_target(x):
    nu, de = K.to_sympy(x).as_numer_denom()
    num, den = sp.Poly(nu, rs), sp.Poly(de, rs)
    if target in ("P3", "P4", "P34"):
        r0s = {"P3": [-1], "P4": [0], "P34": [-1, 0]}[target]
        return all(sp.expand(num.as_expr().subs(rs, r0)) != 0 and sp.expand(den.as_expr().subs(rs, r0)) != 0
                   for r0 in r0s)
    return sp.gcd(num, pfib).degree() == 0 and sp.gcd(den, pfib).degree() == 0


def at_target(x):
    ex = sp.factor(K.to_sympy(x))
    if target in ("P3", "P4", "P34"):
        r0s = {"P3": [-1], "P4": [0], "P34": [-1, 0]}[target]
        return tuple(sp.factor(ex.subs(rs, r0)) for r0 in r0s)
    num, den = sp.fraction(ex)
    return (sp.factor(sp.rem(sp.expand(num), pfib.as_expr(), rs)), sp.factor(sp.rem(sp.expand(den), pfib.as_expr(), rs)))


sol = {}
results = {}
for order, unknowns in ((1, ("n1", "a1")), (2, ("n2", "a2", "e1")), (3, ("n3", "a3", "e2"))):
    eqs = {}
    for kk in ROWS:
        f = ztab[kk][order]
        if sol:
            # evaluate known unknowns
            f = f.compose([(VARS[u], S2(v)) for u, v in sol.items()])
        eqs[kk] = f
    M, b = {}, {}
    for kk in ROWS:
        f = eqs[kk]
        assert all(sum(m[1:]) <= 1 for m, cc in f.terms()), ("nonlinear", order, kk)
        M[kk] = [f.coeff(VARS[u]) for u in unknowns]
        b[kk] = f.coeff(1)
    m = len(unknowns)
    chosen = None
    cands = list(combinations(ROWS, m))
    if order == 3:
        cands = [results[2][0]]
    elif order == 2 and sys.argv[-1].startswith("piv="):
        cands = [tuple(sys.argv[-1][4:].split(","))]
    for piv in cands:
        mat = sp.Matrix([[K.to_sympy(x) for x in M[kk]] for kk in piv])
        det = K.convert(sp.cancel(mat.det()))
        if det and unit_at_target(det):
            chosen = piv
            break
    if not chosen:
        for piv in combinations(ROWS, m):
            mat = sp.Matrix([[K.to_sympy(x) for x in M[kk]] for kk in piv])
            print("minor", piv, sp.factor(mat.det()), flush=True)
        for kk in ROWS:
            print("M", kk, [sp.factor(K.to_sympy(x)) for x in M[kk]], "b", sp.factor(K.to_sympy(b[kk])))
    assert chosen, ("no unit pivot minor", order)
    # Cramer's rule in K
    def detK(rowsM):
        return K.convert(sp.cancel(sp.Matrix([[K.to_sympy(x) for x in rr] for rr in rowsM]).det()))
    D = detK([M[kk] for kk in chosen])
    x = []
    for col in range(m):
        rr = [[(-b[kk] if cc == col else M[kk][cc]) for cc in range(m)] for kk in chosen]
        x.append(detK(rr) / D)
    print(f"order {order}: pivots {chosen}, minor {sp.factor(K.to_sympy(D))}", flush=True)
    for u, v in zip(unknowns, x):
        sol[u] = v
        print(f"  {u} = {sp.factor(K.to_sympy(v))}", flush=True)
        print(f"  {u} at target: {at_target(v)}", flush=True)
    res = {}
    for kk in ROWS:
        if kk in chosen:
            continue
        val = b[kk] + sum((cl * sol[u] for cl, u in zip(M[kk], unknowns)), K.zero)
        res[kk] = val
        print(f"  residual {kk}: {sp.factor(K.to_sympy(val))}", flush=True)
    if order == 1:
        assert all(v == 0 for v in res.values()), ("inconsistent at order 1", order)
    for kk, v in res.items():
        if v != 0:
            print(f"  residual {kk} at target: {at_target(v)}", flush=True)
    results[order] = (chosen, res)

# Combinations of the order-3 residuals that annihilate the order-2 residual vector identically in r.
_, f2 = results[2]
piv3, g3 = results[3]
assert piv3 == results[2][0], "pivot rows must agree at orders 2 and 3"
nonzero = [k for k, v in f2.items() if v != 0]
print("order-2 residual rows not identically zero:", nonzero, flush=True)
for k in nonzero:
    if unit_at_target(f2[k]):
        print(f"  order-2 residual {k} is a UNIT at the target: {at_target(f2[k])}", flush=True)
if nonzero:
    k0 = nonzero[0]
    for k in f2:
        if k == k0:
            continue
        ratio = f2[k] / f2[k0]
        nu, de = K.to_sympy(ratio).as_numer_denom()
        print(f"  ratio f[{k}]/f[{k0}] = {sp.factor(K.to_sympy(ratio))}", flush=True)
        obs = g3[k] - ratio * g3[k0]
        print(f"  obstruction g[{k}] - ratio g[{k0}] = {sp.factor(K.to_sympy(obs))}", flush=True)
        print(f"     ratio at target {at_target(ratio)}; obstruction at target {at_target(obs)}", flush=True)
else:
    for k, v in g3.items():
        print(f"  order-3 residual {k} at target: {at_target(v)}", flush=True)
print("seconds", round(time.time() - t0, 1))
print("complete")
