"""M276. Print the low rows of X162's exact engine on the plateau, with all pairs.

Run from the repository root:  swarm/sw run M276 swarm/M276/rows4.py
Variables (X162/cartesian.py): k, ki=1/k, nu=n, ni=1/n, x=-n*sigma, P0=p=D log k + x, T0=Y=tau-I2+n/K,
Pi,Ti their derivatives; (a,b) first pair, (c,d) second pair.
Nothing is written to disk.
"""
import sys
import time

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

t0 = time.time()
rows = C.raw(top=4, plateau=True)
print("time", round(time.time() - t0, 1))
for s, f in rows.items():
    print(s, "terms", len(f))
print("Q2 =", rows["Q2"])
print("C32 =", rows["C32"])
