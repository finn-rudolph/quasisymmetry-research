"""M173 referee: 2-adic content of M152 alt. 2's route-A data (the lane's scratch/M173/sylv/inputs.json, equal to
my sympy rebuild from scratch/M152/nz_resV.pkl, review/res_check.py): per polynomial the 2-adic valuations of the
coefficients, and the fraction of coefficient products that are 0 mod 2^64 (the products a frozen checkSum or
CertBranch check would form: each such product hashes like every other one in the kernel).
usage: swarm/sw run M173 swarm/M173/review/v2pairs.py
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
d = json.loads((ROOT / "scratch/M173/sylv/inputs.json").read_text())


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


V = {}
for k, B in d["B"].items():
    vals = [c for row in B for c in row if c]
    V[k] = sorted(v2(c) for c in vals)
    print(f"B_{k}: {len(vals)} coefficients, up to {max(abs(c).bit_length() for c in vals)} bits; 2-adic valuation "
          f"min/median/max {V[k][0]}/{V[k][len(vals) // 2]}/{V[k][-1]}; leading U-coefficient valuations "
          f"{[v2(c) for c in B[-1] if c]}")
for k, R in d["R"].items():
    vals = [c for c in R if c]
    vs = sorted(v2(c) for c in vals)
    cl = Counter(abs(c) % 2 ** 64 for c in vals)
    print(f"R_{k}: {len(vals)} coefficients; valuation min/median/max {vs[0]}/{vs[len(vs) // 2]}/{vs[-1]}; "
          f"low-64 classes {len(cl)}")
for a, b in (("3P", "3P"), ("3P", "34"), ("3P", "45"), ("34", "45"), ("45", "45")):
    tot = len(V[a]) * len(V[b])
    hit = sum(1 for x in V[a] for y in V[b] if x + y >= 64)
    print(f"B_{a} x B_{b}: {hit / tot:.2f} of the coefficient products are 0 mod 2^64")
