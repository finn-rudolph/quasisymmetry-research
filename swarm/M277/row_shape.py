"""M277. Shape of the three P4 rows of X162 (particular branch): which variables occur, with which degrees.
Run: swarm/sw run M277 swarm/M277/row_shape.py > swarm/M277/row_shape.txt
"""
import sys
sys.path.insert(0, "swarm/X162")
import cartesian as C

raw = C.raw(top=4, plateau=False)
names = C.names
for s in ("Q2", "C32", "Q3"):
    d = raw[s].to_dict()
    deg = {}
    for mon in d:
        for i, e in enumerate(mon):
            e = int(e)
            if e:
                deg[names[i]] = max(deg.get(names[i], 0), e)
    print(s, "terms", len(d), "| variables and maximal degrees:", dict(sorted(deg.items())))
    # the part of highest jet order
    top = max(int(v[1:]) for v in deg if v[0] in "PT" and v[1:].isdigit())
    print("   highest jet order:", top, "| degree in P%d: %d, in T%d: %d" % (top, deg.get(f"P{top}", 0), top, deg.get(f"T{top}", 0)))
    lin = []
    for mon, c in d.items():
        e = {names[i]: int(x) for i, x in enumerate(mon) if int(x)}
        if f"P{top}" in e or f"T{top}" in e:
            lin.append((str(c), e))
    print("   terms containing the top jets:", lin[:12], "..." if len(lin) > 12 else "")
