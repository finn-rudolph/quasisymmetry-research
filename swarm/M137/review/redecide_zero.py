"""Referee: the vanishing components (z = 0 or small quadrupole = 0) of (A) and (C), re-decided stratum by stratum
with Singular (all six rows at once), as redecide_A.py / redecide_C.py do for the generic components.

    swarm/sw run M137 swarm/M137/review/redecide_zero.py > swarm/M137/review/redecide_zero.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import redecide_A as RA  # noqa: E402
import redecide_C as RC  # noqa: E402

t0 = time.time()
X, L, hF = sp.symbols("X L hF")
m, d, q, t = sp.symbols("m d q t")
U2tri = [[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]]

if __name__ == "__main__":
    # (A)
    RA.run_family("U10", "U1", [[(0, 1, 1), (1, 2, 0), (0, -1, 0)]], m, q,
                  lambda info: [("L=-X/m", {L: -X / m}, [X])], lambda a, b, kind: a > 0 and b < 1 + 2 * a, zero=True)
    for barred in (True, False):
        RA.run_family("U2" + ("b0" if barred else "u0"), "U2", U2tri, m, t,
                      lambda info: [("L=-X/m", {L: -X / m}, [X])], lambda a, b, kind: a > F(1, 2) and b < a,
                      barred=barred, zero=True)
    RA.run_family("B0", "B", [[(0, 1, 1), (-1, 0, 0), (0, -1, 0)], [(0, 1, 1), (0, -1, 0), (1, 1, 0)]], d, q,
                  lambda info: [("hF=X^2", {hF: X ** 2}, [L])] if info["rep"][0] <= 0 else [("free", {}, [L])],
                  lambda a, b, kind: b <= 1 if a <= 0 else b < 1 + a, zero=True)
    for barred in (True, False):
        RA.run_family("B2" + ("b0" if barred else "u0"), "B2", U2tri, d, t, lambda info: [("x bdd", {}, [L])],
                      lambda a, b, kind: a > F(1, 2) and b < a, barred=barred, zero=True)
    # (C)
    RC.run("CU10", "CU1", [[(1, 1, 1), (1, 2, 0), (0, -1, 0)]], m, q,
           lambda info: [("L=X/m", {L: X / m}, [X])], lambda a, b, kind: a > 1 and b < 2 * a - 1, zero=True)
    for barred in (True, False):
        for g0 in (False, True):
            RC.run(f"CU2{'b0' if barred else 'u0'}{' omG=0' if g0 else ''}", "CU2",
                   [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], m, t, lambda info: [("L=X/m", {L: X / m}, [X])],
                   lambda a, b, kind: a > 1 and b < a, barred=barred, zero=True, omG0=g0)
    RC.run("CB0", "CB", [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], d, q, lambda info: [("A=0", {X: 0}, [L])],
           lambda a, b, kind: a > 1 and b <= a, zero=True)
    for barred in (True, False):
        RC.run(f"CB4{'b0' if barred else 'u0'}", "CB4", [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], d, t,
               lambda info: [("b bdd", {}, [L])], lambda a, b, kind: a > 1 and b < a, barred=barred, zero=True)
    print(f"total {time.time() - t0:.0f}s")
