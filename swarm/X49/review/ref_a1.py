# Last updated 2026-11-27 12:45 by the referee of X49 (Claude Opus 5.5)
"""Referee's independent re-derivation of X49's A1 (the level-8 quotient at the raw (h,s) corner).

Written from theorem.md's statements, not from X49's scripts. Builds the raw rows from M48's j48.build_raw directly
(no cache), then checks:
  1. every row is affine in level 8, with k8v0, k8v1 only through U = s*k8v0 - (2h+s)*k8v1;
  2. the quotient rows Q(lower, Y, T) (exact divisions, remainders asserted zero) compose back to the raw rows under
     Y = U + beta*C, T = h*C, C = k8v6 (flint), and the same identity in Singular over Q for the rows with level 8;
  3. rows 56 and 54 are 280*Y and -96*T plus level <= 7 terms (so Y, T are integral when levels 3-7 are);
  4. the explicit zero s=0, k3v0=-g1/12-h^3/3, Y=T=0, other lower normals 0 annihilates all 76 quotient rows;
  5. mod p: every sheet normal vanishes on the quotient face h=s=0, g1 != 0 (17 Rabinowitsch runs, msolve);
  6. mod p: the 76 x 18 Jacobian in (s, 17 normals) has no kernel vector at any sheet point with g1 != 0
     (18 kernel charts v_c = 1, msolve) -- a formulation without pivoting;
  7. mod p: the first-pole chart k4v0 = u/s, h = s*H (rows through level 5; levels 4 and 5 rows separately),
     initial forms computed here, guard g1*u, msolve.
Run: swarm/sw run X49 swarm/X49/review/ref_a1.py <scratch dir>
"""
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
from qslib import msolve, singular

sys.path.insert(0, "swarm/M48")
import j48  # noqa: E402

P = 65521
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
t0 = time.time()

C0, names0, rows0, _, _ = j48.build_raw(10, "sym", "sym", 0, quiet=True)
act = j48.active(rows0, names0)
idx = [names0.index(n) for n in act]
R = fmpq_mpoly_ctx.get(tuple(act), ordering="degrevlex")
rows = [R.from_dict({tuple(m[i] for i in idx): c for m, c in r.terms()}) for r in rows0]
g = dict(zip(act, R.gens()))
print("raw:", len(act), "coordinates", act, len(rows), "rows", sum(map(len, rows)), "terms", flush=True)
assert len(rows) == 76

L8 = ("k8v0", "k8v1", "k8v6")
lowernames = [n for n in act if n not in L8]
h, s = g["h"], g["s"]

# 1. affine in level 8, U-structure
lev8rows = []
for i, r in enumerate(rows):
    ix = [act.index(n) for n in L8]
    assert all(sum(m[k] for k in ix) <= 1 for m in r.monoms()), i
    c0, c1, c6 = (r.derivative(n) for n in L8)
    if c0 or c1 or c6:
        lev8rows.append(i)
    assert s * c1 + (2 * h + s) * c0 == 0, i
print("1. affine in level 8; k8v0,k8v1 only via U in all rows; rows with level 8:", lev8rows, flush=True)

# 2. quotient
Q = fmpq_mpoly_ctx.get(tuple(lowernames + ["Y", "T"]), ordering="degrevlex")
gq = dict(zip(Q.names(), Q.gens()))
beta_R = (4 * h**2 + 12 * h * s - 8 * g["k3v3"]) / 7 + fmpq(1, 14)


def toQ(f):
    pos = [act.index(n) for n in lowernames]
    return Q.from_dict({tuple(m[k] for k in pos) + (0, 0): c for m, c in f.terms()})


def toR_sub(f):
    # Q-polynomial -> R-polynomial with Y = U + beta*C, T = h*C
    U = s * g["k8v0"] - (2 * h + s) * g["k8v1"]
    Cc = g["k8v6"]
    vals = [g[n] for n in lowernames] + [U + beta_R * Cc, h * Cc]
    return f.compose(*vals, ctx=R)


quot = []
for i, r in enumerate(rows):
    low = r.subs({n: 0 for n in L8})
    c0 = r.derivative("k8v0")
    c6 = r.derivative("k8v6")
    a, rem = divmod(c0, s)
    assert rem == 0, i
    d, rem = divmod(c6 - a * beta_R, h)
    assert rem == 0, i
    q = toQ(low) + toQ(a) * gq["Y"] + toQ(d) * gq["T"]
    assert toR_sub(q) == r, i
    assert all(int(c.q) % P for c in q.coeffs()), i
    quot.append(q)
print("2. exact divisions and composition identity Q(Y,T) = raw row for all 76 rows (flint)", flush=True)

# same identity for the level-8 rows in Singular over Q
vars_all = act + ["Y", "T"]
Rall = fmpq_mpoly_ctx.get(tuple(vars_all), ordering="degrevlex")


def lift(f, ctx_names):
    pos = [vars_all.index(n) for n in ctx_names]
    out = {}
    for m, c in f.terms():
        e = [0] * len(vars_all)
        for k, ee in zip(pos, m):
            e[k] = ee
        out[tuple(e)] = c
    return Rall.from_dict(out)


sc = [singular.ring(0, vars_all)]
for k, i in enumerate(lev8rows):
    sc.append(singular.ideal([lift(rows[i], act)], name=f"Fr{k}"))
    sc.append(singular.ideal([lift(quot[i], list(Q.names()))], name=f"Fq{k}"))
sc.append("poly U=s*k8v0-(2*h+s)*k8v1; poly beta=(4*h^2+12*h*s-8*k3v3)/7+1/14;")
sc.append("int bad=0;")
for k in range(len(lev8rows)):
    sc.append(f"if (subst(subst(Fq{k}[1],Y,U+beta*k8v6),T,h*k8v6)-Fr{k}[1]!=0) {{ bad=bad+1; }}")
sc.append(singular.emit("bad", "bad"))
ans = singular.run("\n".join(sc), timeout=120, cores="4-7", max_rss_gb=2.5)
print("2b. Singular over Q, identity on the level-8 rows:", ans.summary(), ans.values if ans.ok else ans.reason,
      flush=True)
assert ans.ok and ans.values["bad"] == "0"

# 3. rows 56 and 54
for i, var, coef in ((56, "Y", 280), (54, "T", -96)):
    q = quot[i]
    assert q.derivative(var) == Q.constant(coef), (i, q.derivative(var))
    other = "T" if var == "Y" else "Y"
    assert not q.derivative(other)
    assert not q.derivative(var).derivative(var)
print("3. row 56 = 280*Y + (levels<=7), row 54 = -96*T + (levels<=7): exact", flush=True)

# 4. explicit zero
normals = ["k3v0", "k3v1", "k3v3", "k4v1", "k4v2", "k4v4", "k5v1", "k5v2", "k5v4", "k6v1", "k6v2", "k6v5",
           "k7v1", "k7v2", "k7v5", "Y", "T"]
horiz = ["h", "g1", "k4v0", "k5v0", "k6v0", "k7v0"]
assert sorted(normals + horiz + ["s"]) == sorted(Q.names()), (sorted(Q.names()))
zero = {n: Q.constant(0) for n in normals + ["s"]}
zero["k3v0"] = -gq["g1"] / 12 - gq["h"]**3 / 3
bad = [i for i, q in enumerate(quot) if q.compose(*[zero.get(n, gq[n]) for n in Q.names()])]
print("4. explicit zero residual rows:", bad, flush=True)
assert not bad

# 5. face: each sheet normal vanishes on V(face) with g1 != 0 (msolve, Rabinowitsch)
face = [q.subs({"h": 0, "s": 0}) for q in quot]
face = [f for f in face if f]
fvars = [n for n in Q.names() if n not in ("h", "s")]
targets = [("k3v0", gq["k3v0"] + gq["g1"] / 12)] + [(n, gq[n]) for n in normals if n != "k3v0"]
units5 = 0
for n, tgt in targets:
    path = OUT / f"face_{n}.ms"
    msolve.write_input(path, face, P, fvars, guards=[gq["g1"]], target=tgt, keep_unused=True)
    run = msolve.run_msolve(path, mode="g2", linalg=2, threads=2, timeout=120, max_rss_gb=2.4, cores="4-7")
    if not run.answer.ok or not run.answer.is_unit:
        print("5. FACE TARGET NOT UNIT", n, run.summary(), flush=True)
        raise SystemExit(3)
    units5 += 1
print(f"5. face h=s=0, g1!=0: all {units5} sheet normals in the radical (msolve -l 2, UNIT each)", flush=True)

# 6. Jacobian kernel charts
cols = ["s"] + normals
sheet = {n: Q.constant(0) for n in normals + ["s", "h"]}
sheet["k3v0"] = -gq["g1"] / 12
J = [[q.derivative(c).compose(*[sheet.get(n, gq[n]) for n in Q.names()]) for c in cols] for q in quot]
K = fmpq_mpoly_ctx.get(("g1", "k4v0", "k5v0", "k6v0", "k7v0") + tuple(f"v{j}" for j in range(18)),
                       ordering="degrevlex")
gk = dict(zip(K.names(), K.gens()))


def toK(f):
    pos = [Q.names().index(n) for n in ("g1", "k4v0", "k5v0", "k6v0", "k7v0")]
    for m, _ in f.terms():
        assert all(m[k] == 0 for k in range(len(m)) if k not in pos), "Jacobian entry outside the sheet coordinates"
    return K.from_dict({tuple(m[k] for k in pos) + (0,) * 18: c for m, c in f.terms()})


JK = [[toK(e) for e in row] for row in J]
for c in range(18):
    vv = [gk[f"v{j}"] if j != c else K.constant(1) for j in range(18)]
    eqs = [sum((e * v for e, v in zip(row, vv)), K.constant(0)) for row in JK]
    eqs = [e for e in eqs if e]
    kvars = [n for n in K.names() if n != f"v{c}"]
    path = OUT / f"kernel_{c}.ms"
    msolve.write_input(path, eqs, P, kvars, guards=[gk["g1"]], keep_unused=True)
    run = msolve.run_msolve(path, mode="g2", linalg=2, threads=2, timeout=120, max_rss_gb=2.4, cores="4-7")
    if not run.answer.ok or not run.answer.is_unit:
        print("6. KERNEL CHART NOT UNIT", cols[c], run.summary(), flush=True)
        raise SystemExit(3)
print("6. Jacobian (s + 17 normals) at h=s=0 on the sheet: all 18 kernel charts UNIT (msolve -l 2); "
      "full column rank 18 at every sheet point with g1 != 0", flush=True)


# 7. first k4v0 pole chart: h = s*H, k4v0 = u/s, rows through level `depth`
def level(n):
    return int(n[1]) if n.startswith("k") else 0


def rowlevel(r):
    return max((level(n) for n, dd in zip(act, r.degrees()) if dd), default=0)


ih, is_, iu = act.index("h"), act.index("s"), act.index("k4v0")
for depth in (4, 5):
    init = []
    for r in rows:
        if rowlevel(r) > depth:
            continue
        # s-adic order of h^a s^b k4v0^c with h = s*H, k4v0 = u/s: a + b - c
        orders = [m[ih] + m[is_] - m[iu] for m in r.monoms()]
        lo = min(orders)
        init.append(R.from_dict({tuple(0 if k == is_ else e for k, e in enumerate(m)): c
                                 for (m, c), o in zip(r.terms(), orders) if o == lo}))
    pvars = [n for n in act if n != "s" and level(n) <= depth]
    path = OUT / f"pole4_depth{depth}.ms"
    msolve.write_input(path, init, P, pvars, guards=[g["g1"] * g["k4v0"]], keep_unused=True)
    run = msolve.run_msolve(path, mode="g2", linalg=2, threads=2, timeout=120, max_rss_gb=2.4, cores="4-7")
    print(f"7. first k4v0 pole, depth {depth}: {len(init)} rows,", run.summary(), flush=True)
    if not run.answer.ok:
        raise SystemExit(3)
print(f"done in {time.time() - t0:.0f} s", flush=True)
