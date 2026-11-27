# Last updated 2026-11-27 15:26 by the referee of X49's continuation (Claude Opus 5.5)
"""Referee's independent re-derivation of X49's continuation closures (earlier.md, result.md).

Written from earlier.md's statements, not from X49's scripts (it imports neither partial49 nor the lane's caches):
  0. raw rows from M48's j48.build_raw directly; level 8 removed through the ACCEPTED quotient (Y, T; rows 56, 54,
     constant pivots), then levels 7, 6, 5 by OWN affine eliminations: variables of a level in the reverse order of
     X49's (v5, v2, v1, v0) where a monomial pivot exists at each step, else in X49's order; pivot row = the
     lowest-index row linear in the variable with a coefficient that is a constant times a monomial in (h, s, g1)
     (X49's code takes the shortest such row); parameter monomials stripped; rows made p-primitive.  This gives
     necessary systems P7', P6', P5' (any raw zero over the torus, whatever its high levels, is a zero of each).
  1. P7': the exact s = 0 graph (s = 0, k3v0 = -g1/12 - h^3/3, other lower normals 0) annihilates every row over Q;
     the face h = s = 0, g1 != 0 lies in the linear sheet (12 Rabinowitsch targets, msolve -l 2); the Jacobian in
     (s, 12 normals) at the sheet has no kernel vector at any sheet point (13 kernel charts, msolve).
  2. P6' (and X49's P_6, argv[2]): graph identity; the face with z = 0 lies in the sheet (8 targets); 9 vertical
     kernel charts (no s);
     the divided system Q = P6'(graph + s (1, u)) / s (exact division); its face at h = s = 0: msolve solve mode
     (number of points, multiplicity), Singular over Q (vdim, g1-eliminant, lex shape basis and its p-integrality);
     the Jacobian of Q in all 14 coordinates (u, g1, k4v0, k5v0, h, s) at the face: 14 kernel charts; where the s
     chart is not unit, the s-chart kernel system in solve mode (how many centres carry an s-tangent).
Run: swarm/sw run X49 swarm/X49/review/ref_c2.py <scratch dir> [X49's partial6.pkl]   (writes <scratch dir>/proj.pkl)
"""
import pickle
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, fmpz
from qslib import msolve, singular

sys.path.insert(0, "swarm/M48")
import j48  # noqa: E402

P = 65521
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
T0 = time.time()


def say(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


def level(n):
    return int(n[1]) if n.startswith("k") else 0


C0, names0, rows0, _, _ = j48.build_raw(10, "sym", "sym", 0, quiet=True)
act = j48.active(rows0, names0)
idx = [names0.index(n) for n in act]
L8 = ("k8v0", "k8v1", "k8v6")
low = [n for n in act if n not in L8]
R = fmpq_mpoly_ctx.get(tuple(low), ordering="degrevlex")
g = dict(zip(low, R.gens()))
Rfull = fmpq_mpoly_ctx.get(tuple(act), ordering="degrevlex")
raw = [Rfull.from_dict({tuple(m[i] for i in idx): c for m, c in r.terms()}) for r in rows0]
assert len(raw) == 76
say("raw rows", len(raw), "coordinates", act)
h, s, g1 = g["h"], g["s"], g["g1"]
PARAMS = {"h", "s", "g1"}
pidx = [low.index(n) for n in ("h", "s", "g1")]


def toR(f):
    pos = [act.index(n) for n in low]
    return R.from_dict({tuple(m[k] for k in pos): c for m, c in f.terms()})


def vp(x):
    x = fmpz(x)
    if x == 0:
        return 10 ** 9
    k = 0
    while x % P == 0:
        x //= P
        k += 1
    return k


def primitive(f):
    """divide by the largest monomial in (h, s, g1) dividing f, then make f p-primitive."""
    if not f:
        return f
    e = f.term_content().monoms()[0]
    pe = tuple(v if j in pidx else 0 for j, v in enumerate(e))
    if any(pe):
        f = f / R.from_dict({pe: 1})
    k = min(vp(c.p) - vp(c.q) for c in f.coeffs())
    if k:
        f = f * fmpq(P) ** (-k)
    return f


# ---- level 8 through the accepted quotient: row = low + a*Y + d*T, Y = U + beta*k8v6, T = h*k8v6
beta = (4 * h**2 + 12 * h * s - 8 * g["k3v3"]) / 7 + fmpq(1, 14)
lowparts, Ys, Ts = [], [], []
for i, r in enumerate(raw):
    lo = toR(r.subs({n: 0 for n in L8}))
    c0 = toR(r.derivative("k8v0"))
    c6 = toR(r.derivative("k8v6"))
    assert not r.derivative("k8v0").derivative("k8v0") and not r.derivative("k8v6").derivative("k8v6")
    a, rem = divmod(c0, s)
    assert rem == 0, i
    d, rem = divmod(c6 - a * beta, h)
    assert rem == 0, i
    lowparts.append(lo)
    Ys.append(a)
    Ts.append(d)
assert Ys[56] == R.constant(280) and not Ts[56] and Ts[54] == R.constant(-96) and not Ys[54]
Yv = -lowparts[56] / 280          # Y = -(low_56)/280
Tv = lowparts[54] / 96            # T = low_54/96
rows = []
for i in range(76):
    if i in (54, 56):
        continue
    f = primitive(lowparts[i] + Ys[i] * Yv + Ts[i] * Tv)
    if f:
        rows.append(f)
say("level 8 removed by Y (row 56) and T (row 54):", len(rows), "rows")


def is_param_monomial(c):
    if len(c) != 1:
        return False
    m = c.monoms()[0]
    return all(e == 0 or j in pidx for j, e in enumerate(m))


def eliminate_level(rows, lev, order):
    rows = list(rows)
    pivots = []
    todo = list(order)
    while todo:
        for vname in todo:
            j = low.index(vname)
            cand = [k for k, f in enumerate(rows) if f.degrees()[j] == 1 and is_param_monomial(f.derivative(vname))]
            if cand:
                break
        else:
            raise SystemExit("no monomial pivot for any of %s" % todo)
        todo.remove(vname)
        k = cand[0]
        f = rows.pop(k)
        cf = f.derivative(vname)
        f0 = f.subs({vname: 0})
        new = []
        for q in rows:
            dq = q.degrees()[j]
            if dq == 0:
                new.append(q)
                continue
            parts = j48.split_var(q, j, R)
            acc = R.constant(0)
            for i_, qi in parts.items():
                acc += qi * (-f0) ** i_ * cf ** (dq - i_)
            acc = primitive(acc)
            if acc:
                new.append(acc)
        rows = new
        pivots.append((vname, str(cf), len(f)))
    assert not any(f.degrees()[low.index(n)] for f in rows for n in order)
    return rows, pivots


def eliminate_any(rows, lev, names):
    """the reverse of X49's order first; if a level then has no monomial pivot, X49's order (rows still chosen by
    lowest index, not by length as in X49's code)."""
    for order in (names[::-1], names):
        try:
            return eliminate_level(rows, lev, order)
        except SystemExit as e:
            say("level", lev, "order", order, ":", e)
    raise SystemExit(3)


P7, piv7 = eliminate_any(rows, 7, ["k7v0", "k7v1", "k7v2", "k7v5"])
say("P7':", len(P7), "rows", sum(map(len, P7)), "terms; pivots", piv7)
P6, piv6 = eliminate_any(P7, 6, ["k6v0", "k6v1", "k6v2", "k6v5"])
say("P6':", len(P6), "rows", sum(map(len, P6)), "terms; pivots", piv6)
P5, piv5 = eliminate_any(P6, 5, ["k5v0", "k5v1", "k5v2", "k5v4"])
say("P5':", len(P5), "rows", sum(map(len, P5)), "terms; pivots", piv5)
for name, F in (("P7'", P7), ("P6'", P6), ("P5'", P5)):
    assert all(vp(c.q) == 0 for f in F for c in f.coeffs()), name
say("all coefficients of P7', P6', P5' are p-integral, every row p-primitive")
with open(OUT / "proj.pkl", "wb") as fh:
    pickle.dump({"names": low, "P7": [f.to_dict() for f in P7], "P6": [f.to_dict() for f in P6],
                 "P5": [f.to_dict() for f in P5]}, fh)

NORMAL = "k3v0 k3v1 k3v3 k4v1 k4v2 k4v4 k5v1 k5v2 k5v4 k6v1 k6v2 k6v5".split()


def graph(lev):
    nm = [n for n in NORMAL if level(n) < lev]
    v = {n: R.constant(0) for n in nm} | {"s": R.constant(0), "k3v0": -g1 / 12 - h**3 / 3}
    return [v.get(n, g[n]) for n in low], nm


def ms_unit(tag, polys, variables, guards=(), target=None):
    path = OUT / ("%s.ms" % tag)
    msolve.write_input(path, polys, P, variables, guards=list(guards), target=target, keep_unused=True)
    run = msolve.run_msolve(path, mode="g2", linalg=2, threads=4, timeout=120, max_rss_gb=2.4, cores="4-7")
    if not run.answer.ok:
        say("NO ANSWER", tag, run.summary())
        raise SystemExit(3)
    return run.answer.is_unit


def kernel_charts(tag, J, free_names):
    """J: rows of column entries (polynomials in R over free_names). Kernel charts v_c = 1 with g1 guarded."""
    ncol = len(J[0])
    K = fmpq_mpoly_ctx.get(tuple(free_names) + tuple("v%d" % c for c in range(ncol)), ordering="degrevlex")
    gk = dict(zip(K.names(), K.gens()))
    pos = [low.index(n) for n in free_names]

    def toK(f):
        for m in f.monoms():
            assert all(m[k] == 0 for k in range(len(m)) if k not in pos), "entry outside the free coordinates"
        return K.from_dict({tuple(m[k] for k in pos) + (0,) * ncol: c for m, c in f.terms()})

    JK = [[toK(e) for e in row] for row in J]
    bad = []
    for c in range(ncol):
        vv = [gk["v%d" % j] if j != c else K.constant(1) for j in range(ncol)]
        eqs = [sum((e * v for e, v in zip(row, vv)), K.constant(0)) for row in JK]
        eqs = [e for e in eqs if e]
        if not ms_unit("%s_ker%d" % (tag, c), eqs, [n for n in K.names() if n != "v%d" % c], guards=[gk["g1"]]):
            bad.append(c)
    return bad


# ---- 1. P7'
gp, nm7 = graph(7)
res = [i for i, f in enumerate(P7) if f.compose(*gp)]
say("1a. P7' exact s=0 graph residual rows:", res)
assert not res
face7 = [f.subs({"h": 0, "s": 0}) for f in P7]
face7 = [f for f in face7 if f]
fv7 = [n for n in low if n not in ("h", "s")]
bad = [n for n in nm7 if not ms_unit("p7face_" + n, face7, fv7, guards=[g1],
                                     target=(g[n] + g1 / 12 if n == "k3v0" else g[n]))]
say("1b. P7' face h=s=0, g1!=0 inside the sheet: targets not unit:", bad, "of", len(nm7))
assert not bad
sheet = {n: R.constant(0) for n in nm7 + ["h", "s"]} | {"k3v0": -g1 / 12}
sv = [sheet.get(n, g[n]) for n in low]
cols = ["s"] + nm7
J7 = [[f.derivative(c).compose(*sv) for c in cols] for f in P7]
free7 = ["g1", "k4v0", "k5v0", "k6v0"]
bad = kernel_charts("p7", J7, free7)
say("1c. P7' Jacobian (s + %d normals) at the sheet: kernel charts not unit:" % len(nm7), bad, "of", len(cols))
assert not bad

# ---- 2. P6' on z = 0
gp, nm6 = graph(6)
res = [i for i, f in enumerate(P6) if f.compose(*gp)]
say("2a. P6' exact s=0 graph residual rows:", res)
assert not res
face6 = [f.subs({"h": 0, "s": 0}) for f in P6]
face6 = [f for f in face6 if f] + [g["k3v3"]]
fv6 = [n for n in low if n not in ("h", "s") and level(n) < 6]
bad = [n for n in nm6 if n != "k3v3" and not ms_unit("p6face_" + n, face6, fv6, guards=[g1],
                                                     target=(g[n] + g1 / 12 if n == "k3v0" else g[n]))]
say("2b. P6' face with z=0 inside the sheet: targets not unit:", bad)
assert not bad
sheet = {n: R.constant(0) for n in nm6 + ["h", "s"]} | {"k3v0": -g1 / 12}
sv = [sheet.get(n, g[n]) for n in low]
J6 = [[f.derivative(c).compose(*sv) for c in nm6] for f in P6]
bad = kernel_charts("p6v", J6, ["g1", "k4v0", "k5v0"])
say("2c. P6' vertical Jacobian (9 normals) on the z=0 sheet: kernel charts not unit:", bad)
assert not bad

def qcheck(P6, tag):
    """the divided system Q = P6(graph + s(1,u))/s and its face, lex basis and 14-column Jacobian."""
    # divided system Q in a new context: u_<normal>, horizontals, h, s
    qn = ["u_" + n for n in nm6] + ["g1", "k4v0", "k5v0", "h", "s"]
    Q = fmpq_mpoly_ctx.get(tuple(qn), ordering="degrevlex")
    gq = dict(zip(qn, Q.gens()))
    sub = []
    for n in low:
        if n in nm6:
            base = (-gq["g1"] / 12 - gq["h"] ** 3 / 3) if n == "k3v0" else Q.constant(0)
            sub.append(base + gq["s"] * gq["u_" + n])
        elif n in gq:
            sub.append(gq[n])
        else:
            assert not any(f.degrees()[low.index(n)] for f in P6), n
            sub.append(Q.constant(0))
    QQ = []
    for f in P6:
        F = f.compose(*sub, ctx=Q)
        q, rem = divmod(F, gq["s"])
        assert rem == 0
        if q:
            QQ.append(q)
    say(tag, "2d. Q = P6'(graph + s(1,u))/s: exact division,", len(QQ), "rows")
    Q0 = [q.subs({"h": 0, "s": 0}) for q in QQ]
    Q0 = [q for q in Q0 if q]
    qv = [n for n in qn if n not in ("h", "s")]
    path = OUT / ("q0_solve_%s.ms" % tag)
    msolve.write_input(path, Q0, P, qv, guards=[gq["g1"]], keep_unused=True)
    run = msolve.run_msolve(path, mode="solve", threads=4, timeout=300, max_rss_gb=2.4, cores="4-7")
    say(tag, "2e. msolve solve mode on the face of Q (h=s=0, g1 guarded):", run.summary(),
        "dimension", run.answer.dimension, "degree", run.answer.degree)
    qq = [q.subs({"h": 0, "s": 0}) for q in QQ]
    ring = singular.ring(0, qv + ["ig"], name="r0")
    sc = [ring, singular.ideal([q for q in qq if q]),
          "ideal J=I,ig*g1-1; option(redSB); ideal B=std(J);",
          singular.emit("dim", "dim(B)"), singular.emit("vdim", "vdim(B)"),
          "ideal E=eliminate(B," + "*".join(n for n in qv + ["ig"] if n != "g1") + ");",
          singular.emit("elim", "string(E)"),
          singular.ring(0, tuple(n for n in qv + ["ig"] if n != "g1") + ("g1",), order="lp", name="rl"),
          "ideal A=fglm(r0,B);", singular.emit("lex", "string(A)")]
    ans = singular.run("\n".join(sc), timeout=300, max_rss_gb=2.5, cores="4-7")
    if not ans.ok:
        say("Singular over Q failed:", ans.summary(), ans.reason)
        raise SystemExit(3)
    say(tag, "2f. Singular over Q, face of Q:", {k: v[:400] for k, v in ans.values.items() if k != "lex"})
    lex = ans.values["lex"].split(",")
    lexv = [n for n in qv + ["ig"] if n != "g1"] + ["g1"]
    dens = set()
    shape_ok = True


    def Fq(c):
        if hasattr(c, "numerator"):
            return fmpq(int(c.numerator), int(c.denominator))
        return fmpq(c)


    for t in lex:
        pd = msolve.parse_polynomial(t, lexv)
        lead_vars = [m for m in pd if any(m[:-1])]
        if lead_vars:
            if len(lead_vars) != 1 or sum(lead_vars[0][:-1]) != 1:
                shape_ok = False
            lc = pd[lead_vars[0]]
            vals = [Fq(c) / Fq(lc) for c in pd.values()]
        else:
            lc = pd[max(pd)]
            vals = [Fq(c) / Fq(lc) for c in pd.values()]
        dens |= {vp(v.q) for v in vals}
    say(tag, "2g. lex basis over Q:", len(lex), "elements; shape form:", shape_ok,
        "; p-adic valuations of denominators after dividing by leading coefficients:", sorted(dens))
    # Jacobian of Q at the face, all 14 coordinates
    J = [[q.derivative(c).subs({"h": 0, "s": 0}) for c in qn] for q in QQ]
    K = fmpq_mpoly_ctx.get(tuple(qv) + tuple("v%d" % c for c in range(len(qn))), ordering="degrevlex")
    gk = dict(zip(K.names(), K.gens()))
    posq = [qn.index(n) for n in qv]


    def toKq(f):
        return K.from_dict({tuple(m[k] for k in posq) + (0,) * len(qn): c for m, c in f.terms()})


    Q0K = [toKq(q) for q in Q0]
    JK = [[toKq(e) for e in row] for row in J]
    bad = []
    for c in range(len(qn)):
        vv = [gk["v%d" % j] if j != c else K.constant(1) for j in range(len(qn))]
        eqs = Q0K + [e for e in (sum((e * v for e, v in zip(row, vv)), K.constant(0)) for row in JK) if e]
        if not ms_unit("q_%s_ker%d" % (tag, c), eqs, [n for n in K.names() if n != "v%d" % c], guards=[gk["g1"]]):
            bad.append(qn[c])
    say(tag, "2h. Jacobian of Q in all %d coordinates at the face of Q: kernel charts not unit:" % len(qn), bad)
    if "s" in bad:
        c = len(qn) - 1
        vv = [gk["v%d" % j] if j != c else K.constant(1) for j in range(len(qn))]
        eqs = Q0K + [e for e in (sum((e * v for e, v in zip(row, vv)), K.constant(0)) for row in JK) if e]
        path = OUT / ("q_%s_schart_solve.ms" % tag)
        msolve.write_input(path, eqs, P, [n for n in K.names() if n != "v%d" % c], guards=[gk["g1"]],
                           keep_unused=True)
        run = msolve.run_msolve(path, mode="solve", threads=4, timeout=300, max_rss_gb=2.4, cores="4-7")
        say(tag, "2i. s-chart kernel system (face of Q, J v = 0, v_s = 1) in solve mode:", run.summary(),
            "dimension", run.answer.dimension, "degree", run.answer.degree)
    return bad

bad_own = qcheck(P6, "own-P6'")
if len(sys.argv) > 2:
    # X49's P_6 (partial6.pkl from the referee's rerun of partial49.py 6; sha256 checked against the lane's README)
    import hashlib
    data = Path(sys.argv[2]).read_bytes()
    say("X49 P_6 pickle sha256", hashlib.sha256(data).hexdigest())
    names_l, rows_l = pickle.loads(data)
    pos = [names_l.index(n) for n in low]
    assert all(all(m[k] == 0 for k in range(len(names_l)) if k not in pos) for f in rows_l for m in f)
    P6L = [R.from_dict({tuple(m[k] for k in pos): fmpq(a, b) for m, (a, b) in f.items()}) for f in rows_l]
    gp6, _ = graph(6)
    say("X49 P_6:", len(P6L), "rows; exact s=0 graph residual rows:", [i for i, f in enumerate(P6L) if f.compose(*gp6)])
    bad_lane = qcheck(P6L, "X49-P6")
    bad_union = qcheck(P6 + P6L, "union")
say("done")
