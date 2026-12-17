"""Internal exact cross-check of the two emitted identities before the cluster run.

Run from the root with swarm/sw run X275 swarm/X275/readback.py.
This reads only the literal rows, multipliers and scales on disk.
The Lean kernel must still verify both checks.
"""

from collections import defaultdict
from functools import reduce
from operator import or_
from pathlib import Path
import re
import sys


def terms(source, key):
    body = source.split(f"def {key} : CPoly :=", 1)[1].split("\n\n", 1)[0]
    cells = re.findall(r"Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)", body)
    assert len(cells) == body.count("Int.") > 0
    data = [(int(m), int(c) if tag == 'ofNat' else -1 - int(c)) for tag, c, m in cells]
    assert all(0 <= m < 256**7 and c for m, c in data)
    assert all(m < n for (m, _), (n, _) in zip(data, data[1:]))
    return data


def verify(inputs, proof, key, a, b):
    body = proof.split(f"def {key} : Witness :=", 1)[1].split("\n\n", 1)[0]
    scale = int(re.search(r"nat_lit (\d+)", body).group(1))
    refs = re.findall(r"\((\d+), (\w+)\)", body)
    assert scale > 0 and refs
    sums = defaultdict(int)
    sums[a + 256*b] = -scale
    count = 0
    for i, name in refs:
        mult = terms(proof, name)
        row = terms(inputs, 'wRow' if i == '24' else 'residualRow' + i)
        if key == 'zeroV':
            assert i != '24'
            row = [(m, z) for m, z in row if m // 256**3 % 256 == 0]
        u, v = (reduce(or_, (m for m, _ in data), 0) for data in (mult, row))
        for k in range(7):
            assert (u // 256**k % 256) + (v // 256**k % 256) < 256
        count += len(mult)*len(row)
        for m, c in mult:
            for n, z in row:
                sums[m+n] += c*z
    assert all(z == 0 for z in sums.values())
    print(key, len(refs), "rows", count, "term products", len(sums), "coefficients all zero")


if __name__ == "__main__":
    sys.set_int_max_str_digits(0)
    data = Path(__file__).resolve().parents[2] / "lean-pressure/QS/Data"
    inputs = (data / "AlgStarInputs.lean").read_text()
    proof = (data / "AlgStarMixed.lean").read_text()
    verify(inputs, proof, "zeroV", 8, 7)
    verify(inputs, proof, "withPole", 14, 2)
