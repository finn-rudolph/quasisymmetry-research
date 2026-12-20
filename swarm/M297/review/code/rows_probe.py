"""Probe: build X162's reduced P5 rows Q,C,M,N,A,B and report sizes and k-weights."""
import sys, time
sys.path.insert(0, "swarm/X162")
from cartesian import raw, reduced, names
t0 = time.time()
src = raw()
tab = reduced(src, width=6)
print("built in %.1fs" % (time.time() - t0))
ik, iki = names.index("k"), names.index("ki")
for s, f in tab.items():
    ws = set()
    for m, c in f.to_dict().items():
        w = m[ik] - m[iki] + sum(m[j] for j, a in enumerate(names) if a.startswith("T"))
        ws.add(w)
    used = [a for a, d in zip(names, f.degrees()) if d > 0]
    print(s, len(f), "weights", min(ws), max(ws), "vars", " ".join(used))
