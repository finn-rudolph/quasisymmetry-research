# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""Symbolic-parameter export of the (AX_p) conditions by evaluation and interpolation mod p.

The raw stage-L conditions (qslib.engines.pcross, s0 = 0, engine zeros as in pgen.py) are polynomials in the
parameters; their total degree in the parameters is at most D (weights: M35 theorem.md Sec. 4; check with
wcheck.py).  Evaluate the engine at the nodes of the lower set S = {alpha : |alpha| <= D} of a tensor grid (distinct
nodes per axis; S is unisolvent for the polynomials of total degree <= D), and solve the Vandermonde system mod p for
every unknown-monomial coefficient.  The result is written as a pgen.py cache (same key and variable order as a direct
symbolic generation), so pgen.py uses it unchanged.  Validation: `check` compares the interpolant with fresh direct
engine runs at points off the grid (a too-small D is detected there).

    python swarm/M47/interp.py work  --L 10 --p 65521 --zero nr2 --sym h0,g0,p0,l0 --D 8 --chunk 3 --nchunks 16
    python swarm/M47/interp.py assemble --L 10 --p 65521 --zero nr2 --sym h0,g0,p0,l0 --D 8
    python swarm/M47/interp.py check --L 10 --p 65521 --zero nr2 --sym h0,g0,p0,l0 --D 8 --npts 2
Non-symbolic parameters take the values --h0 --g0 --p0 --l0 (defaults 1, 6, 1/2, -1/3).  Point files go to
work/pts_<key>_D<D>/ (one npz per node, restart-safe: existing files are skipped)."""
from __future__ import annotations

import argparse
import itertools
import json
import os
import random
import sys
import time
from fractions import Fraction

import numpy as np
from flint import nmod_mat, nmod_mpoly_ctx, Ordering

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pgen  # noqa: E402

PARS = ("h0", "g0", "p0", "l0")
CPARS = ("hh", "g0", "c0", "p0")
# nodes per axis: distinct small integers (any values work: the conditions are polynomials in the parameters)
NODES = {"h0": [3 + 2 * j for j in range(64)], "g0": [-5 - 3 * j for j in range(64)],
         "p0": [2 + 5 * j for j in range(64)], "l0": [-7 + 4 * j for j in range(64)],
         "hh": [3 + 2 * j for j in range(64)], "c0": [-7 + 4 * j for j in range(64)]}


def lower_set(k, D):
    return [a for a in itertools.product(range(D + 1), repeat=k) if sum(a) <= D]


def setup(a):
    P = CPARS if a.coords == "hc" else PARS
    sym = [s for s in a.sym.split(",") if s]
    assert all(s in P for s in sym)
    sym = [s for s in P if s in sym]                          # engine order
    base = {k: Fraction(getattr(a, k)) for k in P}
    zero = tuple(z for z in a.zero.split(",") if z)
    par_sym = {k: ("sym" if k in sym else base[k]) for k in P}
    key = pgen.cache_key(a.L, a.p, par_sym, zero)
    ptdir = os.path.join(pgen.WORK, "pts_%s_D%d" % (key, a.D))
    return sym, base, zero, par_sym, key, ptdir


def point_par(sym, base, alpha):
    par = dict(base)
    for s, j in zip(sym, alpha):
        par[s] = Fraction(NODES[s][j])
    return par


def run_point(L, p, par, zero):
    from qslib.engines.pcross import conditions, crossing
    n2zero = "nr2" in zero and "ni2" in zero
    extra = tuple(z for z in zero if not (n2zero and z in ("nr2", "ni2")))
    if "hh" in par:
        from pcross2 import crossing2
        SB, LS, _ = crossing2(L, par, p=p, n2zero=n2zero, extra_zero=extra)
    else:
        epar = dict(par)
        epar["s0"] = Fraction(0)
        SB, LS, _ = crossing(L, epar, p=p, vac=False, s0zero=True, n2zero=n2zero, extra_zero=extra, verbose=False)
    return list(SB.names), conditions(SB, LS, L)


def cmd_work(a):
    sym, base, zero, par_sym, key, ptdir = setup(a)
    os.makedirs(ptdir, exist_ok=True)
    S = lower_set(len(sym), a.D)
    mine = [al for i, al in enumerate(S) if i % a.nchunks == a.chunk]
    t0 = time.time()
    done = 0
    for al in mine:
        path = os.path.join(ptdir, "pt_" + "_".join(map(str, al)) + ".npz")
        if os.path.exists(path):
            continue
        t1 = time.time()
        names, rows = run_point(a.L, a.p, point_par(sym, base, al), zero)
        pgen.save_raw(path, names, a.p, rows)
        done += 1
        print("point %s: %d rows, %.1f s, RSS %.0f MB" % (al, len(rows), time.time() - t1, pgen.rss_mb()), flush=True)
    print("chunk %d/%d: %d points computed (%d assigned), %.1f s" % (a.chunk, a.nchunks, done, len(mine),
                                                                       time.time() - t0), flush=True)


def load_point(path):
    z = np.load(path)
    meta = json.loads(bytes(z["meta"]).decode())
    out = []
    for i, (n, nm, r) in enumerate(meta["rows"]):
        out.append(((n, nm, r), z["m%d" % i], z["c%d" % i]))
    return meta["names"], out


def vandermonde_inverse(sym, S, p):
    """inverse mod p of V[alpha, beta] = prod_d x_{d, alpha_d}^beta_d (rows: nodes, columns: monomials)."""
    n = len(S)
    rows = []
    for al in S:
        xs = [NODES[s][j] % p for s, j in zip(sym, al)]
        rows.append([int(np.prod([pow(x, b, p) for x, b in zip(xs, be)], dtype=object) % p) for be in S])
    M = nmod_mat(rows, p)
    Minv = M.inv()
    return np.array([[int(Minv[i, j]) for j in range(n)] for i in range(n)], dtype=np.float64)


def matmul_mod(A, B, p):
    """exact (A @ B) mod p for float64 arrays with entries in [0, p): sums stay below 2^53 if n p^2 < 9e15."""
    assert A.shape[1] * float(p - 1) ** 2 < 9.0e15
    out = np.empty((A.shape[0], B.shape[1]), dtype=np.float64)
    step = 4096
    for j in range(0, B.shape[1], step):
        out[:, j:j + step] = np.fmod(A @ B[:, j:j + step], p)
    return out


def cmd_assemble(a):
    sym, base, zero, par_sym, key, ptdir = setup(a)
    S = lower_set(len(sym), a.D)
    p = a.p
    t0 = time.time()
    pts = []
    for al in S:
        path = os.path.join(ptdir, "pt_" + "_".join(map(str, al)) + ".npz")
        if not os.path.exists(path):
            raise SystemExit("missing point %s (%s)" % (al, path))
        pts.append(load_point(path))
    names0 = pts[0][0]
    labels = [lab for lab, _m, _c in pts[0][1]]
    for nm, rows in pts:
        assert nm == names0, "variable lists differ between points"
        assert [lab for lab, _m, _c in rows] == labels, "condition lists differ between points (a condition vanished?)"
    print("loaded %d points (%.1f s)" % (len(pts), time.time() - t0), flush=True)
    Minv = vandermonde_inverse(sym, S, p)
    print("Vandermonde %d x %d inverted (%.1f s)" % (len(S), len(S), time.time() - t0), flush=True)
    names = list(sym) + list(names0)
    k, nv = len(sym), len(names0)
    Sarr = np.array(S, dtype=np.uint8).reshape(len(S), k)
    out_rows = []
    arrs = {}
    meta = dict(names=names, p=p, rows=[], interp=dict(D=a.D, sym=sym, npts=len(S)))
    maxdeg = 0
    for ci, lab in enumerate(labels):
        # union of unknown monomials over the points
        allm = np.concatenate([rows[ci][1] for _nm, rows in pts], axis=0)
        um, inv = np.unique(allm, axis=0, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        V = np.zeros((len(S), len(um)), dtype=np.float64)
        off = 0
        for ai, (_nm, rows) in enumerate(pts):
            m, c = rows[ci][1], rows[ci][2]
            V[ai, inv[off:off + len(m)]] = c % p
            off += len(m)
        C = matmul_mod(Minv, V, p)                     # C[beta, monomial]
        bi, mi = np.nonzero(C)
        mons = np.concatenate([Sarr[bi], um[mi]], axis=1).astype(np.uint8)
        cofs = C[bi, mi].astype(np.int64)
        if len(bi):
            maxdeg = max(maxdeg, int(Sarr[bi].sum(axis=1).max()))
        arrs["m%d" % ci] = mons
        arrs["c%d" % ci] = cofs
        meta["rows"].append(list(lab))
        print("  %-10s r=%d: %d monomials in the unknowns, %d terms, max parameter degree %d" % (
            lab[1], lab[2], len(um), len(cofs), int(Sarr[bi].sum(axis=1).max()) if len(bi) else -1), flush=True)
    arrs["meta"] = np.frombuffer(json.dumps(meta).encode(), dtype=np.uint8)
    path = os.path.join(pgen.WORK, key + ".npz")
    if os.path.exists(path) and not a.force:
        path = os.path.join(pgen.WORK, key + "_interp.npz")
    tmp = path + ".tmp%d.npz" % os.getpid()
    np.savez_compressed(tmp, **arrs)
    os.replace(tmp, path)
    print("written %s: max parameter degree %d (bound D = %d)%s; %.1f s" % (
        path, maxdeg, a.D, "  WARNING: degree reaches D, raise D" if maxdeg >= a.D else "", time.time() - t0), flush=True)


def cmd_check(a):
    """compare the interpolated cache with direct engine runs at random points off the grid."""
    sym, base, zero, par_sym, key, ptdir = setup(a)
    path = os.path.join(pgen.WORK, key + ".npz")
    if a.cache:
        path = a.cache
    ctx, names, rows = pgen.load_raw(path)
    rng = random.Random(a.seed)
    ok = True
    for t in range(a.npts):
        vals = {s: rng.randrange(100, a.p - 100) for s in sym}
        par = dict(base)
        par.update({s: Fraction(v) for s, v in vals.items()})
        t1 = time.time()
        names_pt, rows_pt = run_point(a.L, a.p, par, zero)
        ctx_pt = nmod_mpoly_ctx.get(names_pt, a.p, Ordering.degrevlex)
        img = []
        for n in names:
            img.append(ctx_pt.constant(vals[n]) if n in vals else ctx_pt.gens()[names_pt.index(n)])
        bad = 0
        if len(rows_pt) != len(rows):
            print("  point %s: %d conditions directly, %d in the cache" % (vals, len(rows_pt), len(rows)))
            ok = False
            continue
        for (n1, nm1, r1, f1), (n2, nm2, r2, f2) in zip(rows, rows_pt):
            assert (nm1, r1) == (nm2, r2)
            g = f1.compose(*img, ctx=ctx_pt)
            if g != f2:
                bad += 1
        print("  point %s: %d of %d conditions differ (direct run %.1f s)" % (vals, bad, len(rows), time.time() - t1),
              flush=True)
        ok = ok and bad == 0
    print("CHECK %s" % ("OK" if ok else "FAILED"), flush=True)
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["work", "assemble", "check", "count"])
    ap.add_argument("--L", type=int, default=10)
    ap.add_argument("--p", type=int, default=65521)
    ap.add_argument("--zero", default="nr2")
    ap.add_argument("--sym", default="hh,g0,c0,p0")
    ap.add_argument("--D", type=int, default=8)
    ap.add_argument("--coords", default="hc", choices=["hp", "hc"])
    ap.add_argument("--hh", default="13/12")
    ap.add_argument("--c0", default="1/6")
    ap.add_argument("--h0", default="1")
    ap.add_argument("--g0", default="6")
    ap.add_argument("--p0", default="1/2")
    ap.add_argument("--l0", default="-1/3")
    ap.add_argument("--chunk", type=int, default=0)
    ap.add_argument("--nchunks", type=int, default=1)
    ap.add_argument("--npts", type=int, default=2)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--cache", default="")
    ap.add_argument("--force", type=int, default=0)
    a = ap.parse_args()
    if a.mode == "count":
        sym = [s for s in a.sym.split(",") if s]
        print(len(lower_set(len(sym), a.D)))
        return 0
    return {"work": cmd_work, "assemble": cmd_assemble, "check": cmd_check}[a.mode](a) or 0


if __name__ == "__main__":
    sys.exit(main())
