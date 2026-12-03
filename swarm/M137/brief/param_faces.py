"""M137 brief writer, first test: faces of X75's hF = 0 alternative-1 pole, parametric in the decay order r,
with the corrections kept symbolic (the referee's method of swarm/X75/review/alt1_corner_faces.py, made parametric).

Frame: the X75 referee's symmetric Frenet section (swarm/X75/review/alt1_frenet.py docstring), beta = 1, hF = 0:
    K = Kb = kap = k^(1/2), u = ub = 1/kap, a = x + 1/k, b = x - 1/k, g = a kap, gb = b kap,
    i tau = sp = (1/k - z)/2, Q^F = (a - l/2 - sp)/2, Qb^F = (b - l/2 + sp)/2, Q_{j+1} = (D + 2 sp) Q_j,
    Qb_{j+1} = (D - 2 sp) Qb_j, and z := k (D x + x^2) (the slope equation D x = -x^2 + z/k holds identically).
Parametric decay: pi stands for k^(-r) with r a ring symbol, x = pi xi, l = pi la, D = l E (E = k d/dk), so
    D kap = l kap / 2, D pi = -r l pi, D xi_j = l xi_{j+1}, D la_j = l la_{j+1},
xi_j = E^j xi, la_j = E^j la. At a Puiseux place xi -> X, la -> L and xi_j, la_j -> 0 for j >= 1 (the corrections).
Every monomial kap^a pi^b has order k^(a/2 - r b). Rows: X64's C3 and X73's res_L45.json (loader of the X75 referee).

The face of a row on an r-interval is its top-order group; the test asks whether the group, at the corrections set to
zero, is nonzero, and whether it vanishes identically once the constants it fixes are specialised (only then may the
next group be read off without knowing the size of the corrections).

    swarm/sw run M137 swarm/M137/brief/param_faces.py          > param_faces.txt       (1/4 < r < 1, about 1 min)
    swarm/sw run M137 swarm/M137/brief/param_faces.py --fast   > param_faces_fast.txt  (0 < r < 1/4 and 1 < r < 3/2)
"""
import sys
import time
from fractions import Fraction
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X75/review"))
from bishop_series import CONSTS, load_rows  # noqa: E402

t0 = time.time()
NJ = 9
names = ["kap", "kapi", "pi", "r"] + [f"xi{j}" for j in range(NJ + 1)] + [f"la{j}" for j in range(NJ + 1)] + CONSTS
R = fmpq_mpoly_ctx.get(tuple(names))
G = dict(zip(names, R.gens()))
kap, kapi, pi, r = G["kap"], G["kapi"], G["pi"], G["r"]
xi = [G[f"xi{j}"] for j in range(NJ + 1)]
la = [G[f"la{j}"] for j in range(NJ + 1)]
unit = kap * kapi - 1
ell = pi * la[0]
half = R.constant(fmpq(1, 2))

rhs = {"kap": ell * kap * half, "kapi": -ell * kapi * half, "pi": -r * ell * pi}
for j in range(NJ):
    rhs[f"xi{j}"] = ell * xi[j + 1]
    rhs[f"la{j}"] = ell * la[j + 1]
idx = {n: i for i, n in enumerate(names)}


def red(f):
    return f % unit


def D(f):
    out = R.constant(0)
    for n, v in rhs.items():
        dv = f.derivative(idx[n])
        if dv != 0:
            out += dv * v
    deg = f.degrees()
    assert deg[idx[f"xi{NJ}"]] == 0 and deg[idx[f"la{NJ}"]] == 0, "raise NJ"
    return red(out)


x = pi * xi[0]
z = red(kap ** 2 * (D(x) + x * x))
spn = (kapi ** 2 - z) * half
A, B = x + kapi ** 2, x - kapi ** 2
base = {"K0": kap, "Kb0": kap, "u0": kapi, "ub0": kapi, "g0": red(A * kap), "gb0": red(B * kap)}
q = red((A - ell * half - spn) * half)
qb = red((B - ell * half + spn) * half)
for j in range(7):
    base[f"Q{j}"], base[f"Qb{j}"] = q, qb
    q = red(D(q) + 2 * spn * q)
    qb = red(D(qb) - 2 * spn * qb)
print(f"jets {time.time() - t0:.1f}s", flush=True)

FIX = {"hF": 0}


def evalrow(terms):
    cache = {}
    tot = R.constant(0)
    for c, fac in terms:
        t = R.constant(fmpq(c.numerator, c.denominator))
        for v, e in fac:
            if v in CONSTS:
                t = t * (R.constant(FIX[v]) if v in FIX else G[v]) ** e
                continue
            if (v, e) not in cache:
                cache[(v, e)] = red(base[v] ** e)
            t = red(t * cache[(v, e)])
        tot += t
    return red(tot)


rows = load_rows()
want = ["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"]
S = {n: evalrow(rows[n]) for n in want}
S["P"] = S["L5_W12"] + S["L5_W21"]
S["N"] = S["L5_W12"] - S["L5_W21"]
print(f"rows {time.time() - t0:.1f}s; terms", {n: len(S[n]) for n in S}, flush=True)

corr = [idx[f"xi{j}"] for j in range(1, NJ + 1)] + [idx[f"la{j}"] for j in range(1, NJ + 1)]
symX, symL, symr = sp.symbols("X L r")
syms = {n: sp.Symbol(n) for n in names}
syms.update(xi0=symX, la0=symL, r=symr)


def groups(f):
    out = {}
    for e, c in zip(f.monoms(), f.coeffs()):
        key = (int(e[idx["kap"]]) - int(e[idx["kapi"]]), int(e[idx["pi"]]))
        out.setdefault(key, []).append((e, c))
    return out


def to_sympy(terms, drop_corr):
    tot = 0
    for e, c in terms:
        if drop_corr and any(e[i] for i in corr):
            continue
        t = sp.Rational(int(c.p), int(c.q))
        for i, n in enumerate(names):
            if e[i] and n not in ("kap", "kapi", "pi"):
                t *= syms[n] ** int(e[i])
        tot += t
    return sp.expand(tot)


def ordered(f, rval):
    g = groups(f)
    return sorted(g.items(), key=lambda kv: -(Fraction(kv[0][0], 2) - rval * kv[0][1])), g


def report(name, f, rval, interval, depth=3, subs=None):
    """Top groups of f at the sample r = rval; dominance of the top group checked at the interval's endpoints."""
    order, g = ordered(f, rval)
    lo, hi = interval
    top = order[0][0]
    w = lambda key, rv: Fraction(key[0], 2) - rv * key[1]
    for key in g:
        if key != top:
            for rv in (lo, hi):
                if rv is not None:
                    assert w(top, rv) >= w(key, rv), (name, top, key, rv)
    print(f"-- {name}: {len(g)} groups", flush=True)
    for key, terms in order[:depth]:
        full = to_sympy(terms, False)
        free = to_sympy(terms, True)
        if subs:
            full = sp.expand(full.subs(subs))
            free = sp.expand(free.subs(subs))
        print(f"   k^({key[0]}/2 - {key[1]} r): at corrections 0 -> {sp.factor(free)}", flush=True)
        print(f"      corrections present: {full != free}; group identically zero after subs: {full == 0}",
              flush=True)
    return order


# middle interval 1/4 < r < 1 (X75 alt1_zero.md "The pure profile and the middle interval")
def weight(key, rv):
    return Fraction(key[0], 2) - rv * key[1]


def nonzero_groups(f, subs):
    """groups of f after substituting constants (sympy dict), as {key: (full sympy, correction-free sympy)}."""
    out = {}
    for key, terms in groups(f).items():
        full = sp.expand(to_sympy(terms, False).subs(subs))
        if full != 0:
            out[key] = (full, sp.expand(to_sympy(terms, True).subs(subs)))
    return out


def top_on(name, f, itv, subs):
    g = nonzero_groups(f, subs)
    lo, hi = itv
    tops = [k for k in g if all(weight(k, lo) >= weight(o, lo) and weight(k, hi) >= weight(o, hi) for o in g)]
    assert len(tops) == 1, (name, itv, sorted(g, key=lambda k: -weight(k, (lo + hi) / 2))[:4])
    key = tops[0]
    full, free = g[key]
    print(f"   {name:7s} on {itv}: top k^({key[0]}/2 - {key[1]} r); correction-free part {sp.factor(free)}; "
          f"corrections in the group: {full != free}", flush=True)
    return key, full, free


o = syms["omF"]
if len(sys.argv) > 1 and sys.argv[1] == "--fast":
    # where the parametric engine stops: top faces on (0, 1/4) and on (1, 3/2), and their restrictions to V = 0
    for itv in ((Fraction(1, 100), Fraction(1, 4)), (Fraction(1), Fraction(3, 2))):
        print(f"top faces on {itv}, no constants fixed", flush=True)
        for name in ("C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"):
            try:
                key, full, free = top_on(name, S[name], itv, {})
            except AssertionError as err:
                print(f"   {name}: no single top on the interval {str(err)[:200]}", flush=True)
                continue
            print(f"      on V = 0: X = rL -> {sp.factor(free.subs(symX, symr * symL))}; X = 0 -> "
                  f"{sp.factor(free.subs(symX, 0))}", flush=True)
    print(f"total {time.time() - t0:.1f}s", flush=True)
    sys.exit(0)
sub = {}
itv = (Fraction(1, 4), Fraction(1))
print("stage 1: top faces on (1/4, 1) (N on (1/3, 1))", flush=True)
for name, var in (("C3", "hFF"), ("L4_H03", "hFFF"), ("L5_H04", "hFFFF"), ("L4_W11", "lFF"), ("P", "mFFF"),
                  ("N", "mFFG")):
    key, full, free = top_on(name, S[name], (Fraction(1, 3), Fraction(1)) if name == "N" else itv, sub)
    assert full == free, "top group carries corrections"
    v = syms[var]
    sol = sp.solve(free, v)
    assert len(sol) == 1
    sub[v] = sp.expand(sol[0])
    print(f"      -> {var} = {sub[v]}", flush=True)
print("stage 2: after the solves, the top groups vanish identically? next faces", flush=True)
eqs = {}
for name in ("C3", "L4_H03", "L5_H04"):
    key, full, free = top_on(name, S[name], itv, sub)
    eqs[name] = free
symR = sp.Symbol("R")
E3 = []
for name in ("C3", "L4_H03", "L5_H04"):
    e = sp.factor(eqs[name].subs(symL, symR * symX))
    print(f"   {name}: {e}", flush=True)
    num = sp.factor(sp.cancel(e / symX ** 2))
    E3.append(sp.expand(sp.numer(num) * sp.denom(num)))
print("   at X = 0:", [sp.factor(eqs[n].subs(symX, 0)) for n in ("C3", "L4_H03", "L5_H04")], flush=True)
GB = sp.groebner([sp.Poly(sp.expand(e), symR, o, symr).as_expr() for e in E3], symR, o, symr, order="lex")
uni = [g for g in GB.exprs if not g.has(symR) and not g.has(o)]
print("   univariate generator in r:", [sp.factor(u) for u in uni], flush=True)
print(f"total {time.time() - t0:.1f}s", flush=True)
