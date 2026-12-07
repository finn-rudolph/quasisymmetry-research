"""M148 brief writer, first test, part 2: a threefold over a position surface on which q = c d is algebraic over C(t).

On S put y = Dt/t, kappa(t) = q, k1 = t kappa'/kappa, k2 = t k1', ... so D kappa = kappa k1 y, D k_j = k_{j+1} y, and
d = kappa/c. Then u + v = Dq/q = k1 y, so v = k1 y - u, and the two field equations Du = A + e - u^2,
Dv = A - e - v^2 give D(u + v) = 2A - u^2 - v^2, i.e. the e-free relation
    Rel := 2A - u^2 - v^2 - D(k1 y) = 0 ,
which is affine in u: Rel = L u + N. If L != 0, u = -N/L is a function of (t, c, a) and the jets, e is then fixed by
Du = A + e - u^2, and every remaining condition (W := De - D_e, D Xi_4) must vanish identically in (c, a) at the
generic t: S is the graph over the (t, c, a)-space. Equivalently, with D' the chart field extended to the jets
(D'u = A + e - u^2, D'e = D_e): Rel, D'Rel, D'^2 Rel and (D Xi_4)| vanish on S; D'Rel is affine in e with
coefficient L. This script prints L and, at random rational constants, jets and (t, c, a), solves Rel = 0 for u and
D'Rel = 0 for e and evaluates D'^2 Rel and (D Xi_4)| exactly: nonzero means no S over a generic such surface.

Usage: case_gamma.py [--dl0] [--seed N]
"""
import random
import sys
import time
from collections import defaultdict
from fractions import Fraction

from flint import fmpq, fmpq_mpoly_ctx

from common import CH, Dchart, FIELD, xi4

T0 = time.time()
args = sys.argv[1:]
DL0 = "--dl0" in args
SEED = int(args[args.index("--seed") + 1]) if "--seed" in args else 1
rng = random.Random(SEED)


def rq():
    return Fraction(rng.choice([-1, 1]) * rng.randint(1, 30), rng.randint(1, 13))


CONSTV = {n: rq() for n in ("dl", "hF", "hFF", "omF", "omG", "lFF", "lFG", "lGG")}
CONSTV.update({n: Fraction(0) for n in ("hFFF", "hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")})
if DL0:
    CONSTV["dl"] = Fraction(0)
print("constants", {k: str(v) for k, v in CONSTV.items() if v}, flush=True)

# ring: t ti c ci a u kp kpi k1 k2 k3 k4 Li (Li = 1/L, introduced later)
TN = ("t", "ti", "c", "ci", "a", "u", "kp", "kpi", "k1", "k2", "k3", "k4")
RT = fmpq_mpoly_ctx.get(TN)
IX = {n: i for i, n in enumerate(TN)}
G = dict(zip(TN, RT.gens()))


def K(x):
    return RT.constant(fmpq(x.numerator, x.denominator))


def norm(f):
    out = defaultdict(fmpq)
    pairs = ((IX["t"], IX["ti"]), (IX["c"], IX["ci"]), (IX["kp"], IX["kpi"]))
    for ex, co in zip(f.monoms(), f.coeffs()):
        ex = list(ex)
        for i, j in pairs:
            m = min(ex[i], ex[j])
            ex[i] -= m
            ex[j] -= m
        out[tuple(ex)] += co
    return RT.from_dict({k: v for k, v in out.items() if v})


t, ti, c, ci, a, u, kp, kpi, k1, k2, k3, k4 = (G[n] for n in TN)
dl, hF = K(CONSTV["dl"]), K(CONSTV["hF"])
d, di = norm(kp * ci), norm(kpi * c)
y = norm(2 * (c + d - a) - dl * t)
sigma = norm(dl * t + 2 * (c - d))
V = norm(k1 * y - u)
der = {"t": t * y, "ti": -ti * y, "c": c * (u + sigma), "ci": -ci * (u + sigma), "a": hF - a * a - 2 * dl * t * c,
       "kp": kp * k1 * y, "kpi": -kpi * k1 * y, "k1": k2 * y, "k2": k3 * y, "k3": k4 * y}
der = {k: norm(w) for k, w in der.items()}


def D(f, dd):
    out = RT.constant(0)
    for n, w in dd.items():
        df = f.derivative(IX[n])
        if not df.is_zero():
            out += df * w
    return norm(out)


def sub(f, uu, vv, ee):
    s = {"t": t, "ti": ti, "c": c, "ci": ci, "d": d, "di": di, "a": a, "u": uu, "v": vv, "e": ee}
    for n in CH:
        if n not in s:
            s[n] = K(CONSTV[n])
    return norm(f.compose(*[s[n] for n in CH], ctx=RT))


A = sub(FIELD["A"], u, V, RT.constant(0))
Rel = norm(2 * A - u * u - V * V - D(norm(k1 * y), der))
iu = IX["u"]
print(f"Rel: {len(Rel)} terms, degree in u = {Rel.degrees()[iu]}  {time.time()-T0:.1f}s", flush=True)
L = RT.constant(0)
N = RT.constant(0)
for ex, co in zip(Rel.monoms(), Rel.coeffs()):
    e2 = list(ex)
    k = e2[iu]
    e2[iu] = 0
    m = RT.from_dict({tuple(e2): co})
    if k == 1:
        L += m
    elif k == 0:
        N += m
    else:
        raise SystemExit("Rel not affine in u")
print(f"L = {L}", flush=True)
print(f"N: {len(N)} terms", flush=True)

# D' on the ring with u and e as variables: D'u = A| + e - u^2, D'e = E| (v = k1 y - u, d = kappa/c substituted).
# On S (u = -N/L, e from D'Rel = 0): D'^2 Rel and (D_chart Xi_4)| must vanish identically in (c, a).
TN2 = TN + ("e",)
RT2 = fmpq_mpoly_ctx.get(TN2)
lift = lambda f: f.compose(*RT2.gens()[:len(TN)], ctx=RT2)
G2 = dict(zip(TN2, RT2.gens()))
IX2 = {n: i for i, n in enumerate(TN2)}


def norm2(f):
    out = defaultdict(fmpq)
    pairs = ((IX2["t"], IX2["ti"]), (IX2["c"], IX2["ci"]), (IX2["kp"], IX2["kpi"]))
    for ex, co in zip(f.monoms(), f.coeffs()):
        ex = list(ex)
        for i, j in pairs:
            m = min(ex[i], ex[j])
            ex[i] -= m
            ex[j] -= m
        out[tuple(ex)] += co
    return RT2.from_dict({k: v for k, v in out.items() if v})


e2 = G2["e"]
sub2 = {"t": G2["t"], "ti": G2["ti"], "c": G2["c"], "ci": G2["ci"], "d": lift(d), "di": lift(di), "a": G2["a"],
        "u": G2["u"], "v": lift(V), "e": e2}
for n in CH:
    if n not in sub2:
        sub2[n] = RT2.constant(fmpq(CONSTV[n].numerator, CONSTV[n].denominator))
compose2 = lambda f: norm2(f.compose(*[sub2[n] for n in CH], ctx=RT2))
A2 = compose2(FIELD["A"])
E2 = compose2(FIELD["D_e"])
der2 = {k: lift(w) for k, w in der.items()}
der2["u"] = norm2(A2 + e2 - G2["u"] ** 2)
der2["e"] = E2


def D2(f):
    out = RT2.constant(0)
    for n, w in der2.items():
        df = f.derivative(IX2[n])
        if not df.is_zero():
            out += df * w
    return norm2(out)


Rel2 = lift(Rel)
DRel = D2(Rel2)
print(f"D'Rel: {len(DRel)} terms, degree in e {DRel.degrees()[IX2['e']]}  {time.time()-T0:.1f}s", flush=True)
DDRel = D2(DRel)
print(f"D'^2 Rel: {len(DDRel)} terms  {time.time()-T0:.1f}s", flush=True)
DX = Dchart(xi4())
print(f"D Xi_4 chart: {len(DX)} terms  {time.time()-T0:.1f}s", flush=True)


def ev(f, names, vals):
    """Exact value of a flint polynomial at a point (vals: name -> Fraction)."""
    tot = Fraction(0)
    for ex, co in zip(f.monoms(), f.coeffs()):
        term = Fraction(int(co.p), int(co.q))
        for n, k in zip(names, ex):
            if k:
                term *= vals[n] ** int(k)
        tot += term
    return tot


ie = IX2["e"]
for trial in range(4):
    pt = {n: rq() for n in ("t", "c", "a", "kp", "k1", "k2", "k3", "k4")}
    pt["ti"], pt["ci"], pt["kpi"] = 1 / pt["t"], 1 / pt["c"], 1 / pt["kp"]
    Lv = ev(L, TN, {**pt, "u": Fraction(0)})
    Nv = ev(N, TN, {**pt, "u": Fraction(0)})
    if Lv == 0:
        print("L = 0 at the point; skip")
        continue
    pt["u"] = -Nv / Lv
    # D'Rel is affine in e? solve
    c0 = ev(DRel, TN2, {**pt, "e": Fraction(0)})
    c1 = ev(DRel, TN2, {**pt, "e": Fraction(1)}) - c0
    assert DRel.degrees()[ie] == 1, DRel.degrees()[ie]
    pt["e"] = -c0 / c1
    r_dd = ev(DDRel, TN2, pt)
    dval = pt["kp"] / pt["c"]
    vval = pt["k1"] * (2 * (pt["c"] + dval - pt["a"]) - CONSTV["dl"] * pt["t"]) - pt["u"]
    ch = {"t": pt["t"], "ti": 1 / pt["t"], "c": pt["c"], "ci": 1 / pt["c"], "d": dval, "di": 1 / dval,
          "a": pt["a"], "u": pt["u"], "v": vval, "e": pt["e"], **CONSTV}
    r_x = ev(DX, CH, ch)
    print(f"trial {trial}: D'^2 Rel = {float(r_dd):.4g} (zero: {r_dd == 0}), D Xi4| = {float(r_x):.4g} "
          f"(zero: {r_x == 0})", flush=True)

print(f"done {time.time()-T0:.1f}s")
