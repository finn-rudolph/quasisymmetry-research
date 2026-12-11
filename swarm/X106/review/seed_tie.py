"""Referee probe: do X89's order-0 rows 0, 3, 6 (dl = 1) equal X91's frozen seeds R0_Xi, R1_W12, R2_W21 at dl = 1,
up to a rational scalar?  Reads the cached X89 rows (scratch/X106/rows, hashes checked by stored_c3.verify_rows)."""
import gzip
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M146/attach/rows"))
import laurent  # noqa: E402

rows = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "scratch/X106/rows"
chart = laurent._read(ROOT / "swarm/M146/attach/rows/rows_chart.txt", laurent.ALL)
idl = laurent.ALL.index("dl")


def x89(i):
    out = defaultdict(Fraction)
    with gzip.open(rows / f"{i:02d}.gz", "rt") as fh:
        for line in fh:
            ex, co = line.split()
            n, d = co.split("/")
            e = tuple(map(int, ex.split(",")))  # t, c, d, a, u, v, e, profiles (13)
            out[e[:7] + (0,) + e[7:]] += Fraction(int(n), int(d))
    return {k: v for k, v in out.items() if v}


def at_dl1(p):
    out = defaultdict(Fraction)
    for e, c in p.items():
        out[e[:idl] + (0,) + e[idl + 1:]] += c
    return {k: v for k, v in out.items() if v}


for i, name in [(0, "R0_Xi"), (3, "R1_W12"), (6, "R2_W21")]:
    a, b = x89(i), at_dl1(chart[name])
    ratios = {a[k] / b[k] for k in a.keys() & b.keys()}
    same_support = a.keys() == b.keys()
    print(f"row {i:02d} vs {name} at dl=1: terms {len(a)} / {len(b)}, same support {same_support}, "
          f"ratios {sorted(ratios)[:3]}{' ...' if len(ratios) > 3 else ''}")
