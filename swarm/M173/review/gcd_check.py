"""M173 referee: route A's closing by a second engine (sympy over GF(65521), not flint and not the kernel):
S1 = R1 / W0^5, S2 = R2 / W0^7 (the dropped coefficients exactly 0), 65521 does not divide lc(S1), gcd mod p = 1;
and the control gcd(S1, S1) mod p is not 1.
usage: swarm/sw run M173 swarm/M173/review/gcd_check.py
"""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
d = json.loads((ROOT / "scratch/M173/sylv/inputs.json").read_text())
R1, R2 = d["R"]["3P_34"], d["R"]["3P_45"]
p = 65521
assert sp.isprime(p)
x = sp.symbols("x")
L1, L2 = 5, 7
assert all(c == 0 for c in R1[:L1]) and R1[L1] != 0 and all(c == 0 for c in R2[:L2]) and R2[L2] != 0
S1 = sp.Poly(list(reversed(R1[L1:])), x, modulus=p)
S2 = sp.Poly(list(reversed(R2[L2:])), x, modulus=p)
print("deg S1, S2 over Z:", len(R1) - 1 - L1, len(R2) - 1 - L2, "; lc(S1) mod p:", R1[-1] % p, "; degrees mod p:",
      S1.degree(), S2.degree())
print("gcd(S1, S2) mod p:", sp.gcd(S1, S2).as_expr(), "; control gcd(S1, S1) degree:", sp.gcd(S1, S1).degree())
