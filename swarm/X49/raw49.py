# Last updated 2026-11-27 12:27 by X49
"""Exact model J at the raw (h,s) corner."""
import argparse
import hashlib
import pickle
import sys
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, "swarm/M48")
import j48

P = 65521
SCRATCH = Path("swarm/X49/scratch")
CACHE = SCRATCH / "rawq49.pkl"
NORMAL = ("k3v0 k3v1 k3v3 k4v1 k4v2 k4v4 k5v1 k5v2 k5v4 "
          "k6v1 k6v2 k6v5 k7v1 k7v2 k7v5 k8v6").split()


def load_raw(rebuild=False):
    if rebuild or not CACHE.exists():
        _, names, rows, _, _ = j48.build_raw(10, "sym", "sym", 0, quiet=True)
        active = j48.active(rows, names)
        order = [names.index(name) for name in active]
        polynomials = [
            {
                tuple(mon[i] for i in order): (int(c.p), int(c.q))
                for mon, c in row.terms()
            }
            for row in rows
        ]
        with CACHE.open("wb") as out:
            pickle.dump((active, polynomials), out, protocol=4)
    print("Raw cache SHA-256", hashlib.sha256(CACHE.read_bytes()).hexdigest(), flush=True)
    with CACHE.open("rb") as inp:
        names, polynomials = pickle.load(inp)
    ctx = fmpq_mpoly_ctx.get(tuple(names), ordering="degrevlex")
    rows = [
        ctx.from_dict({mon: fmpq(num, den)
                       for mon, (num, den) in poly.items()})
        for poly in polynomials
    ]
    assert all(den % P for poly in polynomials for _, den in poly.values())
    return ctx, dict(zip(names, ctx.gens())), rows


def specialize(gens, row, **values):
    return row.compose(*(values.get(name, gen) for name, gen in gens.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    ctx, g, rows = load_raw(parser.parse_args().rebuild)
    print(len(g), "coordinates,", len(rows), "rows,", sum(map(len,rows)), "terms")
