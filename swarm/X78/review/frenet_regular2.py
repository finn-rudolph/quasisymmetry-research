"""Continuation of frenet_regular.py: first nonzero relative T-orders of rows and the mixed combination."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flint import fmpq
import frenet_regular as F

for par in (False, True):
    R, G, ev, coef = F.run(par, N=4)
    for k, f in ev.items():
        nz = [j for j in range(0, 9) if coef(f, j) != 0]
        print("parabolic" if par else "h!=0", k, "nonzero T-orders", nz[:4])
    M = ev["W30"] - fmpq(35, 4)*ev["W11"]
    for j in range(0, 7):
        c = coef(M, j)
        if c != 0:
            print("  M T^%d:" % j, c)
            break
