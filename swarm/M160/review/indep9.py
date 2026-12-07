"""M160 referee: independent checks of N = 0 with rows 0-8, on the rows of a second exporter.

Rows: X89 referee's second exporter (swarm/X89/review/indep_rows.py, built on X88's lane engine raw.py, section K=1),
not the lane's (X89 generators.py = X88 referee's own.py, section Kb=1). Cached as a pickle in $SCRATCH (not in git).

Modes
  rows                 export and cache; compare rows 0-8 with the lane's scratch rows if present
  boundary             own boundary forms b_i of rows 0-8: lifts9.json syzygies vanish; chart a=1 tops of rows 0-8
                       against (3(U+V)-4G, 2E-(U-V), UV) (Singular, Q[U,V,E,G]); a=0 boundary of rows 0-8 vs 24 rows
  closed C0 D0 part    closed fibre z=0 at direction (1,C0,D0) with rows 0-8 + lifts9: Singular char 0
                       part=global: dim and degree of the corrected scheme on the cover; part=local: local lengths of
                       J0 at p_v, p_u, q (ordering ds) and of I0:h^k
  jets v|u             own symbolic four-jets with rows 0-8 (70 columns, no eta elimination, fraction-free)
"""
import json
import os
import pickle
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "X89" / "review"))
from indep_rows import rows as export  # noqa: E402
import indep_checks as IC  # noqa: E402
from qslib import singular  # noqa: E402

SUB = list(range(9))
LIFTS9 = ROOT / "swarm" / "M160" / "n0" / "lifts9.json"
SCRATCH = Path(os.environ.get("SCRATCH", str(ROOT / "swarm" / "M160" / "scratch" / "review")))
SCRATCH.mkdir(parents=True, exist_ok=True)
CACHE = SCRATCH / "indep_rows24.pkl"
say = IC.say


def get_rows():
    if CACHE.exists():
        return pickle.loads(CACHE.read_bytes())
    R = export(None, log=say)
    CACHE.write_bytes(pickle.dumps([{k: (int(c.p), int(c.q)) for k, c in r.items()} for r in R]))
    return get_rows()


def rows9():
    from flint import fmpq
    R = get_rows()
    return [{k: fmpq(p, q) for k, (p, q) in R[i].items()} for i in SUB]


def corrected9(S):
    rels = json.loads(LIFTS9.read_text())
    out = []
    for r in rels:
        assert {e[0] for e in r} <= set(SUB)
        acc = defaultdict(Fraction)
        for i, A, U, V, E, j, n in r:
            if j:
                continue
            for (a, u, v, e, h), c in S[i].items():
                acc[(a + A, u + U, v + V, e + E, h)] += n * c
        acc = {m: c for m, c in acc.items() if c}
        assert all(m[4] >= 1 for m in acc), "lift not divisible by h at z=0"
        out.append({(a, u, v, e, h - 1): c for (a, u, v, e, h), c in acc.items()})
    return out


def mode_rows():
    t0 = time.time()
    R = rows9()
    say(f"second exporter: rows 0-8 cached, term counts {[len(r) for r in R]} [{time.time()-t0:.0f}s]")
    lane = ROOT / "swarm" / "M160" / "scratch" / "rows"
    if (lane / "00.gz").exists():
        import gzip
        from flint import fmpq
        for i in SUB:
            theirs = {}
            with gzip.open(lane / f"{i:02d}.gz", "rt") as fh:
                for line in fh:
                    ex, co = line.split()
                    nn, dd = co.split("/")
                    theirs[tuple(map(int, ex.split(",")))] = fmpq(int(nn), int(dd))
            say(f"row {i}: equal to the lane's row: {R[i] == theirs}")


def mode_boundary():
    from flint import fmpq_mpoly_ctx
    R = rows9()
    B = IC.boundary(R)
    say("own boundary forms of rows 0-8: single unit t^nu c d at symbolic positions verified")
    ctx = fmpq_mpoly_ctx.get(("a", "u", "v", "e", "G"))
    Bp = [ctx.from_dict({m: IC.F(c) for m, c in b.items()}) for b in B]
    for k, r in enumerate(json.loads(LIFTS9.read_text())):
        s = ctx.constant(0)
        degs = set()
        for i, A, U, V, E, j, n in r:
            assert i in SUB
            s += ctx.from_dict({(A, U, V, E, j): IC.F(n)}) * Bp[i]
            degs.add(IC.DEG[i] + A + U + V + 2 * E)
        say(f"lift {k}: {len(r)} terms, rows {sorted({e[0] for e in r})}, homogeneous {len(degs) == 1}, "
            f"sum A_i b_i == 0: {s == 0}")
        assert len(degs) == 1 and s == 0
    # chart a = 1 tops: substitute a=1 in b_i(a,u,v,e,G), names U,V,E,G
    names = ("U", "V", "E", "G")
    def a1(b):
        out = defaultdict(Fraction)
        for (a, u, v, e, j), c in b.items():
            out[(u, v, e, j)] += c
        return {m: c for m, c in out.items() if c}
    src = [singular.ring(0, names), IC.ideal_text([a1(b) for b in B], names, "T"),
           "ideal K = 3*(U+V)-4*G, 2*E-(U-V), U*V;",
           "ideal sT = std(T); ideal sK = std(K);",
           singular.emit("TinK", "size(reduce(T,sK))"), singular.emit("KinT", "size(reduce(K,sT))")]
    for sub, nm in (((0, 3, 6), "T036"),):
        src.append(IC.ideal_text([a1(B[i]) for i in sub], names, nm) + f" ideal s{nm} = std({nm});")
        src.append(singular.emit(nm, f"size(reduce(K,s{nm}))"))
    v = IC.run(src)
    say(f"chart a=1, rows 0-8 tops vs (3(U+V)-4G, 2E-(U-V), UV): nonzero reductions T mod K {v['TinK']}, "
        f"K mod T {v['KinT']} (0, 0 = equal ideals); K mod rows 0,3,6 only: {v['T036']}")
    # a = 0: boundary on the plane a=0 of P(u,v,e) weighted (1,1,2), with G a parameter
    def a0(b):
        return {(u, v, e, j): c for (a, u, v, e, j), c in b.items() if a == 0}
    R24 = get_rows()
    from flint import fmpq
    B24 = IC.boundary([{k: fmpq(p, q) for k, (p, q) in r.items()} for r in R24])
    # a = 0: top of row 0 and the two conics eta = u s, eta = -v s (s = u + v), exact, all G
    ctxg = fmpq_mpoly_ctx.get(("u", "v", "e", "G"))
    u_, v_, e_, G_ = ctxg.gens()
    def at_a0(b, eta):
        out = ctxg.constant(0)
        for (a, u, v, e, j), c in b.items():
            if a == 0:
                out += IC.F(c) * u_ ** u * v_ ** v * eta ** e * G_ ** j
        return out
    top0 = at_a0(B[0], e_)
    say(f"a=0: top of row 0 == 16(us-eta)(eta+vs): {top0 == 16 * (u_ * (u_ + v_) - e_) * (e_ + v_ * (u_ + v_))}")
    ok = all(at_a0(b, eta) == 0 for b in B for eta in (u_ * (u_ + v_), -v_ * (u_ + v_)))
    say(f"a=0: all rows 0-8 vanish on both conics: {ok}")
    # Hilbert functions of the boundary on the cover, mod 32003 (information; the 24-row std over Q exceeded 2.5 GB)
    names4 = ("a", "u", "v", "w")
    from flint import fmpq
    R24 = get_rows()
    B24 = IC.boundary([{k: fmpq(p, q) for k, (p, q) in r.items()} for r in R24])
    def cov(b, Gval):
        out = defaultdict(Fraction)
        for (a, u, v, e, j), c in b.items():
            out[(a, u, v, 2 * e)] += c * 2 ** e * Fraction(Gval) ** j
        return {m: c for m, c in out.items() if c}
    for Gval in ("0", "7/3"):
        src = [singular.ring(32003, names4),
               IC.ideal_text([cov(b, Gval) for b in B], names4, "A9"),
               IC.ideal_text([cov(b, Gval) for b in B24], names4, "A24"),
               "ideal s9 = std(A9); ideal s24 = std(A24);",
               singular.emit("h9", "string(size(kbase(s9, 40))) + \" \" + string(size(kbase(s9, 41)))"),
               singular.emit("h24", "string(size(kbase(s24, 40))) + \" \" + string(size(kbase(s24, 41)))")]
        v = IC.run(src, timeout=600, rss=2.0)
        say(f"boundary on the cover at G={Gval}, mod 32003: Hilbert function at n=40,41: rows 0-8: {v['h9']}; "
            f"24 rows: {v['h24']}")


def mode_closed(C0, D0, part):
    R = rows9()
    S = IC.state_rows(R, C0, D0)
    L = corrected9(S)
    J = S + L
    names5 = ("a", "u", "v", "w", "h")
    if part == "global":
        src = [singular.ring(0, names5), IC.ideal_text([IC.cover(p) for p in J], names5),
               "ideal G = std(I);", singular.emit("dim", "dim(G)"), singular.emit("mult", "mult(G)"),
               IC.ideal_text([IC.cover(p) for p in S], names5, "I0"), "ideal G0 = std(I0);",
               singular.emit("dim0", "dim(G0)"), singular.emit("mult0", "mult(G0)")]
        v = IC.run(src, timeout=1800, rss=2.5)
        say(f"closed fibre (1,{C0},{D0}), rows 0-8 + lifts9, char 0, cover: dim(cone) {v['dim']}, degree {v['mult']}; "
            f"rows 0-8 alone: dim(cone) {v['dim0']}, degree {v['mult0']}")
        return
    for name, drop, loc in (("p_v", 2, ("a", "u", "e", "h")), ("p_u", 1, ("a", "v", "e", "h")),
                            ("q", 0, ("u", "v", "e", "h"))):
        src = [singular.ring(0, loc, order="ds"), IC.ideal_text([IC.chart(p, drop) for p in J], loc, "J"),
               IC.ideal_text([IC.chart(p, drop) for p in S], loc, "I"),
               singular.emit("J", "vdim(std(J))")]
        if part == "colon":
            for k in (1, 2, 3):
                src.append(singular.emit(f"h{k}", f"vdim(std(quotient(I,h^{k})))"))
        v = IC.run(src, timeout=1800, rss=2.5)
        extra = (f"; I0:h, I0:h^2, I0:h^3: {v['h1']}, {v['h2']}, {v['h3']}" if part == "colon" else "")
        say(f"  (1,{C0},{D0}) char 0 {name}: local length of J0 (rows 0-8 + lifts9) {v['J']}{extra} (before the cover)")


def mode_jets(centre):
    import indep_jets as IJ
    t0 = time.time()
    R = rows9()
    IJ_DEG = IC.DEG
    assert IJ.DEG is IJ_DEG or IJ.DEG == IJ_DEG
    rows = IJ.local_rows(R, centre)
    base = [w for vec in rows for w in IJ.multiples(vec)]
    say(f"jets rows 0-8, centre {centre}: {len(IJ.COLS)} columns, {len(base)} multiples [{time.time()-t0:.0f}s]")
    for k in range(4):
        extra = IJ.multiples({IJ.IDX[(0, 0, 0, k)]: IJ.ONE}) if k else []
        r = IJ.rank(extra + base)
        say(f"  extra h^{k}: rank {r}, dimension {len(IJ.COLS) - r} [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "rows":
        mode_rows()
    elif mode == "boundary":
        mode_boundary()
    elif mode == "closed":
        mode_closed(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif mode == "jets":
        mode_jets(sys.argv[2])
    say("done")
