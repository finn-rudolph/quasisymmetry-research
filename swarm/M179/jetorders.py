"""Highest jet orders in M23's Q2 and in the signed num = R^3 C32red (degree bound in d for first variations)."""
import sys
sys.path.insert(0, "swarm/M23")
from m23rows import build  # noqa: E402
import signed  # noqa: E402

E, rows = build((2, 3))
dg = rows["Q2"].degrees()
for fam in "PT":
    print("Q2 highest %s jet:" % fam, max([j for j in range(E.kmax + 1) if dg[E.idx["%s%d" % (fam, j)]] > 0], default=-1))
print("Q2 uses k1:", dg[E.idx["k1"]] > 0)
S, num, Q2s, info = signed.build(E, rows["Q2"], rows["C32"])
d2 = num.degrees()
print("signed num: highest R jet", max(j for j in range(7) if d2[S.names.index("R%d" % j)] > 0),
      "| F jets", [j for j in range(6) if d2[S.names.index("F%d" % j)] > 0])
