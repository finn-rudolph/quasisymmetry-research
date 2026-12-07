"""X89 referee: second exporter of the 24 rows, from X88's lane engine (swarm/X88/raw.py).

X89's rows come from the X88 referee's engine own.py (mirror section Kb=1). Here the field and the
sectioned raw rows come from X88's own lane code raw.py (section K=1). The jets r_j=(D+u)^(j-1)u, the
substitution and the charged derivatives D+m(a-2c) are written here. delta=1, all 13 profiles symbolic.
Output: for each of the 24 rows, term count and whether it equals X89's scratch row exactly.
Usage: indep_rows.py [rows_dir]   (default swarm/X89/scratch/rows)
"""
import gzip
import hashlib
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

from flint import fmpq

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "X88"))
import raw  # X88 lane engine

OUTPUT = raw.OUTPUT
DEG = {"L4_H03": 4, "L5_W12": 5, "L5_W21": 5, "L5_H04": 6, "L5_H13": 6, "L5_H22": 6, "L5_H31": 6, "L5_H40": 6}


def rows(compare_dir=None, log=print):
    """Return the 24 rows as dicts {(t,c,d,a,u,v,eta,*profiles): fmpq}, delta=1; optionally compare."""
    rows_dir = compare_dir
    t0 = time.time()
    ring, field = raw.solve_field()
    names = ring.names
    R = ring.ring
    env = dict(ring.env)
    env["delta"] = ring.one  # delta = 1
    one = ring.one
    F = {k: ring.normal(raw.evaluate(f, env, one)) for k, f in field.items()}
    idx = {n: i for i, n in enumerate(names)}
    gens = R.gens()
    for k, ik in (("t", "ti"), ("c", "ci"), ("d", "di")):
        F[ik] = ring.normal(-gens[idx[ik]] ** 2 * F[k])

    def D(f):
        out = 0 * one
        for k, val in F.items():
            df = f.derivative(idx[k])
            if df:
                out += df * val
        return ring.normal(out)

    a, u, v, eta = (gens[idx[k]] for k in ("a", "u", "v", "eta"))
    c = gens[idx["c"]]
    mean = ring.normal(F["u"] + u * u - eta)
    assert ring.normal(F["v"] - (mean - eta - v * v)) == 0
    # highest jet index in the outputs
    top = 0
    for name in OUTPUT:
        for mon, _ in raw.row(name)[1]:
            for k, e in mon:
                if k[:1] in "rs" and k[1:].isdigit():
                    top = max(top, int(k[1:]))
    r = {1: u, 2: ring.normal(mean + eta)}
    s = {1: v, 2: ring.normal(mean - eta)}
    for j in range(2, top):
        r[j + 1] = ring.normal(D(r[j]) + u * r[j])
        s[j + 1] = ring.normal(D(s[j]) + v * s[j])
    for j in r:
        if j > 1:
            env[f"r{j}"], env[f"s{j}"] = r[j], s[j]
    log(f"field and jets through {top}: {time.time()-t0:.1f}s")
    prof = raw.PROFILE
    pidx = [idx[p] for p in prof]
    results = []
    out = []
    for i, name in enumerate(OUTPUT):
        m, terms = raw.row(name)
        f = ring.normal(raw.evaluate(terms, env, one))
        if name == "L4_H03":
            m, f = 0, 6 * f
        conn = ring.normal(m * (a - 2 * c))
        for j in range(3):
            index = 3 * i + j
            mine = defaultdict(fmpq)
            for ex, co in zip(f.monoms(), f.coeffs()):
                ex = list(ex)
                assert ex[idx["delta"]] == 0
                key = (ex[0] - ex[1], ex[2] - ex[3], ex[4] - ex[5],
                       ex[idx["a"]], ex[idx["u"]], ex[idx["v"]], ex[idx["eta"]], *(ex[k] for k in pidx))
                mine[tuple(int(x) for x in key)] += co
            mine = {k: q for k, q in mine.items() if q}
            out.append(mine)
            if rows_dir is None:
                if j < 2:
                    f = ring.normal(D(f) + conn * f)
                continue
            theirs = {}
            with gzip.open(rows_dir / f"{index:02d}.gz", "rt") as fh:
                for line in fh:
                    ex, co = line.split()
                    nn, dd = co.split("/")
                    theirs[tuple(map(int, ex.split(",")))] = fmpq(int(nn), int(dd))
            same = mine == theirs
            # velocity degree check against X88's table
            vmax = max(k[3] + k[4] + k[5] + 2 * k[6] for k in mine)
            canon = "".join(f"{','.join(map(str, k))} {q.p}/{q.q}\n" for k, q in sorted(mine.items()))
            sha = hashlib.sha256(canon.encode()).hexdigest()[:16]
            log(f"{index:02d} {name} order {j} terms {len(mine)} (X89 {len(theirs)}) velocity degree {vmax} "
                  f"(nominal {DEG[name]+j}) equal {same} sorted-sha {sha} {time.time()-t0:.1f}s")
            results.append(same)
            if j < 2:
                f = ring.normal(D(f) + conn * f)
    if rows_dir is not None:
        log("ALL 24 ROWS EQUAL" if all(results) else "MISMATCH")
        if not all(results):
            sys.exit(1)
    return out


def main():
    rows_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "swarm/X89/scratch/rows"
    rows(rows_dir, log=lambda s: print(s, flush=True))


if __name__ == "__main__":
    main()
