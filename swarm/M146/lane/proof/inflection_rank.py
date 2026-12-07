"""Inflection stratum (result.md 6.2a), exploration modulo 32003: how many independent conditions do the eight rows
give at each order?  For fixed random constants and fixed x0, y0, the vectors (rho_{0,q},...,rho_{7,q}) are computed
at NP points differing in a0, u0, eta0 (inflection_series.py is run NP times); the rank of the 8 x NP matrix is the
number of independent functions of (a0,u0,eta0) among the eight coefficients, up to cofactors depending on x0,y0.
Usage (from proof/):  python3 inflection_rank.py [order=7] [seed=1] [NP=12] [ontheta]
With 'ontheta' the points are taken on Theta3 = 0 (eta0 a root of the exact Theta3 of inflection_theta3.txt).
"""
import sys, subprocess, re
NO = int(sys.argv[1]) if len(sys.argv) > 1 else 7
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
NP = int(sys.argv[3]) if len(sys.argv) > 3 else 12
p = 32003
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((r for r in range(rk, len(M)) if M[r][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], -1, p); M[rk] = [x * iv % p for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] % p:
                f = M[r][c]; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk
EXTRA = ["ontheta"] if "ontheta" in sys.argv else []
cols = {q: [] for q in range(NO + 1)}
for k in range(NP):
    pr = subprocess.run([sys.executable, "inflection_series.py", str(NO), str(seed), str(100 + k), "dump"] + EXTRA,
                        capture_output=True, text=True)
    if pr.returncode == 3: continue                 # no root of Theta3 at this point
    rows = [list(map(int, l.split()[1:])) for l in pr.stdout.splitlines() if l.startswith("RHO ")]
    assert len(rows) == 8
    for q in range(NO + 1): cols[q].append([rows[l][q] for l in range(8)])
npts = len(cols[0])
print(f"{npts} points" + (" on Theta3 = 0" if EXTRA else ""))
for q in range(NO + 1):
    M = [[cols[q][k][l] for k in range(npts)] for l in range(8)]
    print(f"order {q}: rank of the 8 x {npts} matrix of rho_(l,{q}) = {rank(M)}")

# subsets of rows at orders 4, 5, 6: the rows without level-5 constants at order 4 are R0,R1,R3,R4,R5,R6
for q in (4, 5, 6):
    if q <= NO:
        for name, sub in (("R0,R1,R3,R4,R5,R6", (0, 1, 3, 4, 5, 6)), ("R2,R7", (2, 7)), ("R0", (0,)), ("R1..R7", (1, 2, 3, 4, 5, 6, 7))):
            M = [[cols[q][k][l] for k in range(npts)] for l in sub]
            print(f"order {q}: rank for the rows {name}: {rank(M)}")
