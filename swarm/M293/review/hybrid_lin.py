"""Referee of M293: hybrid check of result.md Sec. 3.3 (linear-tilt partners beside a bounded r = -3/4 place).
Bounded side: this referee's own engine (indb.py) through s^L; partner side: X151's Infinity (as M293 partner34.py).

Rows: X162's Cartesian disk with j2 and c03 free (rows_x162.py: identical to X151's), Riccati, Q, C, M only (no pair).
Chart of X151 level5.md: h = 1/K, s = h^(1/3), x = S n X, p = S n V, T = U/n, X_0 = 1, V_0 = 1 + r = 1/4, U_0 = Z,
D = -2 S n (V - X) h d/dh = -(2/3) S n (V - X) s d/ds, S^2 = -1.  Rows normalised by h = s^3 (weight one in K).
Own series and elimination.  Claims tested:
  * order 0: E = b02 - b20 = -1/4 + S b11 and c30 - c12 = 1/16 (after b11 = 0, c03 = c21);
  * through s^8 (h^(8/3)): the ideal of Ric, Q, C, M with the guard j2 != 0 contains a power of X_{4/3}
    (i.e. ideal + (X_{4/3} w - 1) is the unit ideal): with shear, X_{4/3} = 0.
usage: hybrid_lin.py [L=12] [timeout] [char]   (linear-tilt partners Y^2 = -1/9, 5/583)
"""
import sys, time
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, "swarm/X162")
import cartesian as X
from qslib import singular

T0 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 12
TO = int(sys.argv[2]) if len(sys.argv) > 2 else 900
RHO = fmpq(-3, 4)

ROWS = {s: f for s, f in X.reduced(X.raw(4, plateau=False), width=4).items() if s in "QCM"}   # j2, c03 free; no kernel
WT = dict(Q=1, C=1, M=1)                                    # powers of K

SER = [f"{c}{j}" for c in "XVU" for j in range(1, L + 1)]
PROF = "b20 b02 b11 c30 c21 c12 c03 e40 e31 e22 e13 e04 I2 I4 pp pp2 j2 Z".split()
NAMES = ["S", "nu", "ni"] + SER + PROF + ["wA", "Lm"]
R = fmpq_mpoly_ctx.get(NAMES)
gen = dict(zip(NAMES, R.gens()))
IDX = {s: i for i, s in enumerate(NAMES)}
ZERO, ONE = R.constant(0), R.constant(1)
S, nu, ni = gen["S"], gen["nu"], gen["ni"]
BASE = {"S", "nu", "ni"}


def red(f):
    return (f % (S*S + 1)) % (nu*ni - 1)


def used(f):
    return [NAMES[j] for j, e in enumerate(f.degrees()) if e > 0]


def subst(f, sub):
    if not any(f.degrees()[IDX[k]] > 0 for k in sub):
        return f
    return red(f.compose(*[sub.get(nm, gen[nm]) for nm in NAMES]))


def unit_inverse(c):
    c = red(c)
    if not c or not set(used(c)) <= BASE:
        return None
    d = c.to_dict()
    ks = {int(m[IDX["nu"]]) - int(m[IDX["ni"]]) for m in d}
    if len(ks) != 1:
        return None
    k = ks.pop()
    al = sum((cf for m, cf in d.items() if m[IDX["S"]] == 0), fmpq(0))
    be = sum((cf for m, cf in d.items() if m[IDX["S"]] == 1), fmpq(0))
    nn = al*al + be*be
    if nn == 0:
        return None
    inv = red((al - be*S)*(1/nn)*(ni**k if k >= 0 else nu**(-k)))
    assert red(inv*c) == ONE
    return inv


JET = ['x'] + [f"P{i}" for i in range(13)] + [f"T{i}" for i in range(13)]
TABLE = {}
for s, f in ROWS.items():
    tab = {}
    for mon, cf in f.to_dict().items():
        e = dict(zip(X.names, [int(t) for t in mon]))
        w = e.get('k', 0) - e.get('ki', 0)
        assert w % 2 == 0
        val = -3*w//2                   # k^w = h^(-w/2) = s^(-3w/2); x, P, T bounded
        assert val >= -3*WT[s], (s, w)
        key = tuple((j, e[j]) for j in JET if e.get(j, 0))
        prof = R.constant(cf)
        for nm, p in e.items():
            if not p or nm in JET or nm in ('k', 'ki'):
                continue
            prof = prof*gen[nm]**p
        tab[(val, key)] = tab.get((val, key), ZERO) + prof
    TABLE[s] = {k: red(v) for k, v in tab.items() if red(v)}
print("rows:", {s: len(f) for s, f in ROWS.items()}, flush=True)


def mul(a, b):
    out = [ZERO]*(L + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(L + 1 - i):
                if b[j]:
                    out[i + j] += x*b[j]
    return [red(c) for c in out]


VAL = {}


def build(i):
    def ser(c, c0):
        return [c0] + [VAL.get(f"{c}{j}", gen[f"{c}{j}"]) if j <= i else ZERO for j in range(1, L + 1)]
    Xs, Vs, Us = ser("X", ONE), ser("V", ONE*(1 + RHO)), ser("U", gen["Z"])
    Dm = [red(-fmpq(2, 3)*S*nu*(v - x)) for v, x in zip(Vs, Xs)]

    def D(a):
        return mul(Dm, [red(j*c) for j, c in enumerate(a)])
    jets = {'x': [red(S*nu*c) for c in Xs]}
    p, T = [red(S*nu*c) for c in Vs], [red(ni*c) for c in Us]
    for k in range(10):
        jets[f"P{k}"], jets[f"T{k}"] = p, T
        p, T = D(p), D(T)
    cache = {}

    def prod(key):
        if key in cache:
            return cache[key]
        if not key:
            r = [ONE] + [ZERO]*L
        else:
            (j, pw) = key[-1]
            rest = key[:-1] + (((j, pw - 1),) if pw > 1 else ())
            r = mul(prod(rest), jets[j])
        cache[key] = r
        return r
    out = {}
    for s, tab in TABLE.items():
        acc = ZERO
        for (v, key), prof in tab.items():
            j = i - 3*WT[s] - v
            c = prod(key)
            if 0 <= j <= L and c[j]:
                acc += prof*c[j]
        out[s] = red(acc)
    # Riccati: D x = x^2 + n^2 (1 - h^2) + 2 n T h,  T = U/n,  h = s^3
    xx = jets['x']
    dx, x2 = D(xx), mul(xx, xx)
    c = dx[i] - x2[i] - (nu*nu if i == 0 else ZERO) + (nu*nu if i == 6 else ZERO) - (2*Us[i - 3] if i >= 3 else ZERO)
    out['Ric'] = red(c)
    return out


pool, sol = [], []


def apply(sub):
    global pool
    pool = [(k, subst(f, sub)) for k, f in pool]
    pool = [(k, f) for k, f in pool if f]
    for k in list(VAL):
        VAL[k] = subst(VAL[k], sub)
    for k in sub:
        if k in SER:
            VAL[k] = sub[k]
    for t in range(len(sol)):
        sol[t] = (sol[t][0], subst(sol[t][1], sub))


def pivot(f, v):
    if f.degrees()[IDX[v]] != 1:
        return None
    cf = red(f.derivative(IDX[v]))
    if cf.degrees()[IDX[v]]:
        return None
    inv = unit_inverse(cf)
    if inv is None:
        return None
    return red(-(f - gen[v]*cf)*inv)


def eliminate(cands, labels=None):
    prog = True
    while prog:
        prog = False
        for v in cands:
            for k, f in sorted(pool, key=lambda kv: len(kv[1])):
                if labels is not None and k not in labels:
                    continue
                val = pivot(f, v)
                if val is None:
                    continue
                sol.append((v, val))
                apply({v: val})
                print("   solve", v, "from", k, "(%d terms)" % len(val), flush=True)
                prog = True
                break
            if prog:
                break


for i in range(0, L + 1):
    y = build(i)
    known = dict(sol)
    if i > 0:
        known.update({'b11': ZERO, 'c03': gen['c21']})
    y = {k: subst(subst(f, {kk: vv for kk, vv in known.items() if kk in ('b11', 'c03')}), known) for k, f in y.items()}
    labs = []
    for k, f in y.items():
        if f:
            pool.append((f"{k}{i}", f))
            labs.append(f"{k}{i}")
    print("order s^%d: nonzero" % i, {k: len(f) for k, f in y.items() if f}, "| %.0f s" % (time.time() - T0), flush=True)
    if i == 0:
        eliminate(['c30', 'b02'], labs)
        for v, val in sol:
            print("  ", v, "=", val, flush=True)
        apply({'b11': ZERO, 'c03': gen['c21']})
        for k, f in pool:
            print("   left at order 0:", k, f, flush=True)
    else:
        eliminate([f"X{i}", f"V{i}", f"U{i}"], labs)
        eliminate([f"{c}{j}" for j in range(1, i) for c in "XVU"])
        if i == 4 and "X4" not in VAL:
            # X_{4/3} = 0 is forced when j2 != 0 (indb.py: unit ideal through s^8 with X4 != 0)
            sol.append(("X4", ZERO))
            apply({"X4": ZERO})
            print("   impose X4 = 0 (indb.py)", flush=True)
        eliminate("I4 pp c12".split())
    print("   pool:", [(k, len(f)) for k, f in pool], flush=True)
eliminate("c12 I4 c21 e40 e31 e22 e04 pp2 e13 pp b20".split())
print("solved:", [v for v, _ in sol], flush=True)
print("free series coefficients:", [c for c in SER if c not in VAL and any(gen[c] in [] for _ in [0])] or
      sorted({v for _, f in pool for v in used(f) if v in SER}), flush=True)
for k, f in pool:
    print("  ", k, len(f), used(f), str(f)[:300] if len(f) < 40 else "", flush=True)


# ---------------------------------------------------------------- linear-tilt partners (X151 Infinity), as partner34.py
import io
from contextlib import redirect_stdout
import sympy as sy
sys.path.insert(0, "swarm/X151")
from spin_series import load
from infty_series import Infinity
from zero_norm import coeff
src = load(3)
src = (src[0], {k: u for k, u in src[1].items() if k in ('Q', 'C', 'M', 'C43')})
nS = sy.Symbol('nu')
CH = int(sys.argv[3]) if len(sys.argv) > 3 else 0


def from_sy(e):
    e = sy.together(sy.expand(sy.sympify(e)))
    num = sy.expand(sy.numer(e))
    syms = sorted(num.free_symbols, key=str)
    P = sy.Poly(num, *syms)
    sub = {'nu': nu, 't': gen['Lm']*ni}
    out = ZERO
    for mon, c in P.terms():
        t = R.constant(fmpq(int(sy.Rational(c).p), int(sy.Rational(c).q)))
        for x, k in zip(syms, mon):
            if k:
                t = t*sub.get(str(x), gen.get(str(x)))**k
        out += t
    return red(out)


known = dict(sol)
known.update({'b11': ZERO, 'c03': gen['c21']})
for jj in (0, 1):
    with redirect_stdout(io.StringIO()):
        r = Infinity(jj, 3, src)
        g = r.g
        r.replace(dict(b11=r.zero, b02=g['b20'] - fmpq(1, 4)))
        d0 = r.D
        m = r.pivot(r.evaluate(0)['M'], 'c30')
        r.replace(dict(c30=m))
        y = r.step(1, 0)
        assert not any(y.values())
        z = r.U[1] - g['t']
        y = r.step(2, 0)
    ex = {'pc30': sy.sympify(coeff(r, m, dict(ni=1/nS))) - sy.Symbol('c12') - sy.Rational(1, 16),
          'pU1': coeff(r, z, dict(ni=1/nS)), 'pM2': coeff(r, y['M'], dict(ni=1/nS)), 'pC432': coeff(r, y['C43'], dict(ni=1/nS))}
    dnum = sy.Rational(str(d0))
    part = {k: from_sy(v) for k, v in ex.items()}
    part = {k: subst(subst(f, {kk: vv for kk, vv in known.items() if kk in ('b11', 'c03')}), known) for k, f in part.items()}
    dval = subst(2 - 4*gen['b20'] + 2*gen['b02'] - gen['pp'] - fmpq(int(dnum.p), int(dnum.q)), known)
    eqs = pool + list(part.items()) + [('d', dval)]
    eqs = [(k, f) for k, f in eqs if f]
    print("partner", jj, "d =", dnum, {k: (len(f), used(f)) for k, f in part.items()}, flush=True)
    vs = ["S", "nu", "ni"]
    for _, f in eqs:
        for v in used(f):
            if v not in vs:
                vs.append(v)
    if "j2" not in vs:
        vs.append("j2")
    ix = [IDX[v] for v in vs]

    def tod(f):
        out = {}
        for mm, c in f.to_dict().items():
            assert all(int(e) == 0 for j, e in enumerate(mm) if j not in ix)
            out[tuple(int(mm[j]) for j in ix)] = c
        return out
    sv = ["v" + v for v in vs] + ["zh"]
    polys = [singular.poly(tod(f), sv[:-1], CH or None) for _, f in eqs]
    polys += [singular.poly(tod(S*S + 1), sv[:-1], CH or None), singular.poly(tod(nu*ni - 1), sv[:-1], CH or None), "vj2*zh-1"]
    script = singular.ring(CH, sv, "dp") + "\nideal I = " + ",\n".join(polys) + ";\noption(redSB);\nideal G = std(I);\n"
    script += singular.emit("dim", "dim(G)") + singular.emit("G", "G")
    run = singular.run(script, timeout=TO, max_rss_gb=2.5)
    if not run.ok:
        print("Singular NOT OK:", run.summary())
        print("RESULT linear partner", jj, ": NO ANSWER", flush=True)
        continue
    Gb = run.values["G"]
    print("RESULT linear partner %d (d = %s) + bounded r=-3/4 through s^%d, char %d:" % (jj, dnum, L, CH),
          "UNIT" if Gb.strip() == "1" else "NOT UNIT " + Gb[:1500], "| dim", run.values["dim"], "| %.0f s" % (time.time() - T0), flush=True)
