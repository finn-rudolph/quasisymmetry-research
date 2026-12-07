"""M154: the t-adic normal form of X78 regular_series.py (flat parabolic profile, h_F = 0), printed without
truncation in Y, P.  S = c + d and DP (P = DY, Y = c - d) are solved from H30 - 38 C3/3 and W11 as series in t with
coefficients in Q[x, 1/x, Y, P, b]; then C3, W30, W31, H40 are functions of (x, Y, P, t).
For a sub-wall prime Y has a pole of order w in units of sqrt(t); a monomial t^n Y^j P^k has order 2n - j w + k v(P).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78").resolve()))
from regular_series import Model

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
m = Model(N)
r = m.normalize()
for n in range(1, N + 1):
    print(f"S[{n}] =", m.S[n])
    print(f"DP[{n}] =", m.dp[n])
for name in ("C3", "W30", "W31", "H40"):
    for n, f in enumerate(r[name]):
        if f:
            print(f"{name}[t^{n}] =", f)
