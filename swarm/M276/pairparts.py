"""M276. How the first pair (a,b) enters the P4 and P5 rows of X162's exact engine on the plateau.

Run from the repository root:  swarm/sw run M276 swarm/M276/pairparts.py
Prints, for every row, the part of each bidegree in (a,b), with the second pair (c,d) and the cubic pairs
(a3,b3,c3,d3) set to zero unless stated. Nothing is written to disk.
"""
import sys

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

rows = C.raw(top=4, plateau=True)
g = C.g
names = C.names
ia, ib = names.index("a"), names.index("b")
others = [names.index(s) for s in "c d a3 b3 c3 d3".split()]


def split(f):
    """Parts of f by (deg a, deg b), and by presence of other pairs."""
    parts = {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        key = (mon[ia], mon[ib], tuple(mon[i] for i in others))
        parts.setdefault(key, []).append((mon, co))
    return parts


for s, f in rows.items():
    parts = split(f)
    summary = {}
    for (da, db, oth), terms in parts.items():
        summary[(da, db, oth)] = len(terms)
    print(s, "total", len(f))
    for key in sorted(summary):
        print("   deg(a,b)=", key[:2], "others(c,d,a3,b3,c3,d3)=", key[2], "terms", summary[key])

# the parts quadratic in the first pair, in full
zero = C.zero
for s in ("Q4", "C42", "C43"):
    f = rows[s]
    quad = {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        if mon[ia] + mon[ib] == 2:
            key = (mon[ia], mon[ib])
            m2 = list(mon)
            m2[ia] = 0
            m2[ib] = 0
            quad.setdefault(key, {})[tuple(m2)] = co
    for key, d in sorted(quad.items()):
        poly = C.ring.from_dict(d)
        print(s, "coefficient of a^%d b^%d:" % key, poly)
