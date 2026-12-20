"""M276. The P4 rows on the whole complex null-strain branch  Y = j p  (G = p^2 + Y^2 = 0, (p, Y) != 0).

Run from the repository root:  swarm/sw run M276 swarm/M276/nullbranch.py
Rows: X162/cartesian.py (plateau, all pairs).  Substitution: T_i = j P_i for every i, with j^2 = -1; nothing else.
Prints Q2 and C32 on the branch, their degrees in the jets of p, and the term counts of all six rows.
Nothing is written to disk.
"""
import sys

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402
from flint import fmpq_mpoly_ctx  # noqa: E402

names = list(C.names) + ["j"]
R = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, R.gens()))
j = g["j"]
img = []
for s in C.names:
    if s[0] == "T" and s[1:].isdigit():
        img.append(j*g["P" + s[1:]])
    else:
        img.append(g[s])


def red(f):
    return (f % (g["k"]*g["ki"] - 1)) % (j*j + 1)


rows = C.raw(top=4, plateau=True)
out = {}
for s in ("Q2", "C32", "Q3", "C43", "C42", "Q4"):
    f = red(rows[s].compose(*img))
    out[s] = f
    degs = dict(zip(names, f.degrees()))
    print("ROW", s, "terms", len(f), "| degrees in P0..P4:", [degs.get("P%d" % i, 0) for i in range(5)],
          "| in k, ki:", degs["k"], degs["ki"])
print()
print("Q2 on the branch =", out["Q2"])
print()
print("C32 on the branch =", out["C32"])
