"""M297. 21's divergent full-speed end (no pairs): expand to order N and eliminate greedily."""
import sys
sys.path.insert(0, "swarm/M297/review/code")
from local import make_ring, expand, elim, PROF

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
R, G = make_ring(N)
S, eqs = expand(R, G, N)
names = R.names()
order = []
for m in range(0, N + 1):
    for s in "RQCMNAB":
        if m < len(eqs[s]):
            order.append((f"{s}{m}", eqs[s][m]))
# Riccati at order m+1 belongs with order m (it carries V_m).
PREF_PROF = ["b02", "c30", "c21", "b20", "pp", "I2", "c12", "I4", "e22", "e04", "e31", "e13", "pp2", "e40", "b11"]


def prefer(lab, p):
    m = int(lab[1:])
    jets = [f"{s}{i}" for i in range(N, 0, -1) for s in "XVU"]
    return jets + PREF_PROF


sol, res = elim(R, G, order, prefer, S)
print("solved:", sorted(sol))
print("residual count", len(res))
for lab, p in res:
    vs = [nm for nm, d in zip(names, p.degrees()) if d]
    print(lab, len(p), vs)
    if len(p) < 300:
        print("   ", p)
