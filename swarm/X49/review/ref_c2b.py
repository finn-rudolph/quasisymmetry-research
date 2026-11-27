# Last updated 2026-11-27 15:26 by the referee of X49's continuation (Claude Opus 5.5)
"""Referee's independent check of X49's single-k4v0-pole chain (earlier.md, "A first pole only in k4v0").

Input: the referee's own projection P6' (ref_c2.py, <dir>/proj.pkl), not X49's partial6.pkl; own code; every
decision by msolve -l 2 (X49 used Singular std and its own pivot search).
Charts (t0 = 1/k4v0; all other raw coordinates of levels 3-5 integral; z in (h, s) by the level-3 row):
  A: h = tau*eta, s = tau*U, z = tau*Z, k4v0 = 1/tau      (v(h) >= v(t0); boundary tau)
  B: h = eta, s = eta*tau*U, z = eta*Z, k4v0 = 1/(eta*tau) (v(h) < v(t0); boundary tau, eta)
Each row of P6' is multiplied by the power of the k4v0 denominator and divided by its boundary-monomial content.
A step (normals N, root r): (i) the face (boundary = 0) vanishes at r identically in the free coordinates;
(ii) every point of the face with g1 != 0 has N = r (one Rabinowitsch target per normal); (iii) the face Jacobian in N
at r has no kernel vector at any free point with g1 != 0 (kernel charts); (iv) d = the boundary monomial dividing all
rows at r; substitute N = r + d*N and divide every row by d (exact).  The last step needs F(r) = 0 identically: then
the comparison of the actual zero with r forces all normals equal, so U = 0 and s = 0.
Run: swarm/sw run X49 swarm/X49/review/ref_c2b.py <dir of ref_c2.py>
"""
import pickle
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
from qslib import msolve

P = 65521
OUT = Path(sys.argv[1])
T0 = time.time()


def say(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


def level(n):
    return int(n[1]) if n.startswith("k") else 0


d = pickle.loads((OUT / "proj.pkl").read_bytes())
low = d["names"]
R0 = fmpq_mpoly_ctx.get(tuple(low), ordering="degrevlex")
P6 = [R0.from_dict(f) for f in d["P6"]]
say("P6' rows", len(P6))

base = [n for n in low if 0 < level(n) < 6 and n not in ("k4v0", "k3v3")] + ["g1"]


def chart(kind):
    names = tuple(base) + ("tau", "eta", "U", "Z")
    R = fmpq_mpoly_ctx.get(names, ordering="degrevlex")
    g = dict(zip(names, R.gens()))
    tau, eta, U, Z = g["tau"], g["eta"], g["U"], g["Z"]
    if kind == "A":
        val = {"h": tau * eta, "s": tau * U, "k3v3": tau * Z}
        den, boundary = tau, ["tau"]
    else:
        val = {"h": eta, "s": eta * tau * U, "k3v3": eta * Z}
        den, boundary = eta * tau, ["tau", "eta"]
    j4 = low.index("k4v0")
    rows = []
    for f in P6:
        assert not any(f.degrees()[low.index(n)] for n in low if level(n) >= 6)
        dk = f.degrees()[j4]
        acc = R.constant(0)
        for m, c in f.terms():
            e = m[j4]
            term = R.constant(c) * den ** (dk - e)
            for n, k in zip(low, m):
                if k and n != "k4v0":
                    term *= (val[n] if n in val else g[n]) ** k
            acc += term
        if acc:
            mc = acc.term_content().monoms()[0]
            mono = tuple(k if n in boundary else 0 for n, k in zip(names, mc))
            acc = acc / R.from_dict({mono: 1})
            rows.append(acc)
    return R, g, rows, boundary, val["h"]


def ms_unit(tag, polys, variables, guards=(), target=None):
    path = OUT / ("%s.ms" % tag)
    msolve.write_input(path, polys, P, variables, guards=list(guards), target=target, keep_unused=True)
    run = msolve.run_msolve(path, mode="g2", linalg=2, threads=4, timeout=120, max_rss_gb=2.4, cores="4-7")
    if not run.answer.ok:
        say("NO ANSWER", tag, run.summary())
        raise SystemExit(3)
    return run.answer.is_unit


def step(tag, R, g, rows, boundary, N, root, last=False):
    names = list(R.names())
    zero_b = {b: R.constant(0) for b in boundary}
    rvals = [root.get(n, g[n]) for n in names]
    face = [f.subs({b: 0 for b in boundary}) for f in rows]
    face = [f for f in face if f]
    res = [f for f in face if f.compose(*rvals).subs({b: 0 for b in boundary})]
    assert not res, (tag, "face does not vanish at the root")
    fv = [n for n in names if n not in boundary]
    rt0 = {n: root[n].subs({b: 0 for b in boundary}) for n in N}
    notunit = [n for n in N if not ms_unit("%s_face_%s" % (tag, n), face, fv, guards=[g["g1"]], target=g[n] - rt0[n])]
    free = [n for n in fv if n not in N]
    r0 = [rt0.get(n, g[n]) if n not in boundary else R.constant(0) for n in names]
    J = [[f.derivative(n).compose(*r0) for n in N] for f in face]
    K = fmpq_mpoly_ctx.get(tuple(free) + tuple("v%d" % c for c in range(len(N))), ordering="degrevlex")
    gk = dict(zip(K.names(), K.gens()))
    pos = [names.index(n) for n in free]

    def toK(f):
        for m in f.monoms():
            assert all(m[k] == 0 for k in range(len(m)) if k not in pos)
        return K.from_dict({tuple(m[k] for k in pos) + (0,) * len(N): c for m, c in f.terms()})

    JK = [[toK(e) for e in row] for row in J]
    kbad = []
    for c in range(len(N)):
        vv = [gk["v%d" % j] if j != c else K.constant(1) for j in range(len(N))]
        eqs = [e for e in (sum((e * v for e, v in zip(row, vv)), K.constant(0)) for row in JK) if e]
        if not ms_unit("%s_ker%d" % (tag, c), eqs, [n for n in K.names() if n != "v%d" % c], guards=[gk["g1"]]):
            kbad.append(N[c])
    vals = [f.compose(*rvals) for f in rows]
    say(tag, "normals", N, "| face outside the root:", notunit, "| kernel charts not unit:", kbad)
    if notunit or kbad:
        return None
    if last:
        nz = sum(1 for f in vals if f)
        say(tag, "LAST: rows nonzero at the root:", nz, "(0 = the root is an exact zero: comparison forces s = 0)")
        return nz == 0
    bi = [names.index(b) for b in boundary]
    mono = [min(m[k] for f in vals if f for m in f.monoms()) for k in bi]
    dvs = R.constant(1)
    for b, e in zip(boundary, mono):
        dvs *= g[b] ** e
    assert dvs != R.constant(1), (tag, "no boundary divisor")
    sub = [root[n] + dvs * g[n] if n in N else g[n] for n in names]
    new = []
    for f in rows:
        q, rem = divmod(f.compose(*sub), dvs)
        assert rem == 0
        new.append(q)
    say(tag, "divisor", dvs)
    return new


ok = {}
for kind in ("A", "B"):
    R, g, rows, boundary, hval = chart(kind)
    say("chart", kind, "rows", len(rows))
    N1 = ["U", "Z", "k3v1", "k4v1", "k4v2", "k4v4", "k3v0"]
    r1 = {n: R.constant(0) for n in N1} | {"k3v0": -g["g1"] / 12 - hval**3 / 3}
    rows = step(kind + "1", R, g, rows, boundary, N1, r1)
    assert rows is not None
    if kind == "A":
        N2 = N1 + ["k5v2", "k5v4"]
        r2 = {n: R.constant(0) for n in N2} | {"k4v2": 5 * g["g1"] * g["k5v1"] / 24}
        rows = step("A2", R, g, rows, boundary, N2, r2)
        assert rows is not None
        N3 = N2 + ["k5v1"]
        ok[kind] = step("A3", R, g, rows, boundary, N3, {n: R.constant(0) for n in N3}, last=True)
    else:
        N2 = N1 + ["k5v4"]
        rows = step("B2", R, g, rows, boundary, N2, {n: R.constant(0) for n in N2})
        assert rows is not None
        N3 = N1 + ["k5v2", "k5v4"]
        r3 = {n: R.constant(0) for n in N3} | {"k4v2": 5 * g["g1"] * g["k5v1"] / 24}
        rows = step("B3", R, g, rows, boundary, N3, r3)
        assert rows is not None
        N4 = N3 + ["k5v1"]
        ok[kind] = step("B4", R, g, rows, boundary, N4, {n: R.constant(0) for n in N4}, last=True)
say("single k4v0 pole excluded in charts:", ok)
