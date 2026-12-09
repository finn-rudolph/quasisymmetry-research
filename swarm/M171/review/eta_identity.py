"""Referee check (M171 careful review): the sign and scale of eta are invisible at the stationary points of the
convention check (eta = 0 there for real data), so check that the frozen field fixes them algebraically.
With u = Q'/Q, v = Qb'/Qb one has u' - v' = (Q''/Q - Qb''/Qb) - u^2 + v^2. The frozen data must therefore satisfy
D_u - D_v = 2 eta - u^2 + v^2 exactly for the Lean eta = (Q''/Q - Qb''/Qb)/2 (and fails for -eta, 2 eta).
Tested exactly (Fractions) at random rational points of all 24 symbols.
Run: swarm/sw run M171 swarm/M171/review/eta_identity.py
"""
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "check"))
import convention_check as cc  # noqa: E402

tables = cc.load_tables()
random.seed(20261209)
ok = True
for trial in range(10):
    z = [Fraction(random.choice([-1, 1]) * random.randint(1, 50), random.randint(1, 30)) for _ in range(24)]
    z[7], z[8], z[9] = 1 / z[0], 1 / z[1], 1 / z[2]
    Du = cc.table_eval(tables["D_u"], z, lambda q: q)
    Dv = cc.table_eval(tables["D_v"], z, lambda q: q)
    u, v, e = z[4], z[5], z[6]
    r = Du - Dv - (2 * e - u * u + v * v)
    ok = ok and r == 0
    print(f"point {trial}: D_u - D_v - (2 eta - u^2 + v^2) = {r}")
print("eta identity holds at all points" if ok else "IDENTITY FAILS")
sys.exit(0 if ok else 1)
