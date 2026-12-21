"""Cross-check the displacement input to fifth_bridge before the large build.

swarm/sw run X333 swarm/X333/preflight.py
The kernel subsequently verifies the product identities on the actual tables.
"""
from pathlib import Path
import sys
import traceback

sys.path.insert(0, str(Path("lean-pressure/gen").resolve()))
from conic_shapes import displacement
from conic_lower import reduce_z, b, digit
from fifth_projection import CHART, factors, split_one, data, pack

SLOTS = [5, 11, 2, 3, 4, 8, 7, 13, 16, 17, 14, 32, 27, 22, 38, 33, 28, 44, 39, 34, 29, 24]


def run(a, speed):
    raw = displacement(speed, 4)
    seen = set()
    for _, _, group in factors(*data(a), metric=False, pruned=False):
        for name, m, poly in group:
            if not name.startswith("V") or name in seen:
                continue
            seen.add(name)
            den, tab = raw["NLt".index(name[-1])]
            cols = [{} for j in range(m + 1)]
            for j, p, e, _, z in split_one(name, m, poly, metric=False):
                D, terms = pack(z, CHART[:22])
                assert den % D == 0 and -256 < p < 256 and e in (0, 1)
                shift = max(p, 0) + max(-p, 0) * 256 + e * (1 + 256**6)
                for k, c in terms:
                    assert not digit(k, 1)
                    code = sum(digit(k, i) * 256**r for i, r in enumerate(SLOTS))
                    cols[j] = b.padd(cols[j], {code + shift: (-1)**e * c * (den//D)})
            for j, expected in enumerate(cols):
                original = tab.get((m-j, j), {})
                assert all(digit(k, 6) < 14 for k in original)
                r, _ = reduce_z(original)
                r = {k: c for k, c in r.items() if not digit(k, 23)}
                assert r == b.pred(expected), (a, name, j)
    assert len(seen) == 12
    print(speed, "12 displacement parts agree")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Assertions required")
        run(1, "full")
        run(2, "half")
    except Exception:
        traceback.print_exc()
        sys.exit(3)
