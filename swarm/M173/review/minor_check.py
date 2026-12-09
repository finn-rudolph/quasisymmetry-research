"""M173 referee: the six C3 minors of the lane's export (scratch/M173/minors/*.json) mod 65521, by my own dense
Gaussian elimination in numpy int64 (not flint), against the residue stored in the JSON and M160's verify9.txt;
also the shape facts the lane's table uses (order, nonzeros, max entry bits).
usage: swarm/sw run M173 swarm/M173/review/minor_check.py
"""
import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
P = 65521


def det_mod(M, p):
    A = np.array([[x % p for x in r] for r in M], dtype=np.int64)
    n = A.shape[0]
    det = 1
    for k in range(n):
        piv = next((i for i in range(k, n) if A[i, k] % p), None)
        if piv is None:
            return 0
        if piv != k:
            A[[k, piv]] = A[[piv, k]]
            det = -det
        a = int(A[k, k])
        det = det * a % p
        inv = pow(a, p - 2, p)
        f = (A[k + 1:, k] * inv) % p
        A[k + 1:, k:] = (A[k + 1:, k:] - np.outer(f, A[k, k:]) % p) % p
    return det % p


v9 = (ROOT / "swarm/M160/n0/verify9.txt").read_text()
m160 = [int(x) for x in re.findall(r"residue (\d+) mod 65521", v9)]
print("M160 verify9.txt residues:", m160)
for f in sorted((ROOT / "scratch/M173/minors").glob("*.json")):
    d = json.loads(f.read_text())
    M = d["matrix"]
    n = len(M)
    assert all(len(r) == n for r in M)
    nz = sum(1 for r in M for x in r if x)
    bits = max(abs(x).bit_length() for r in M for x in r)
    r = det_mod(M, P)
    print(f"{f.name}: order {n}, nonzeros {nz}, max entry {bits} bits, det mod {P} = {r} (json {d['det_mod_65521']}, "
          f"in M160's list: {r in m160})")
