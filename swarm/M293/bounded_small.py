"""M293. Bounded r=-3/4 pole: print the small leftover equations (bounded.py through order L)."""
import sys
sys.path.insert(0, "swarm/M293")
from bounded import *
L = int(sys.argv[1])
loc = BLoc(L, pins={}, verbose=0)
a = loc.a
for i in range(1, L*DEN + 1):
    loc.step()
loc.Hval = a.g['nu']
loc.linear_units()
for k, f in loc.eqs:
    if len(f) <= 40:
        print(k, sp.factor(a.sy(f)), flush=True)
    else:
        print(k, len(f), 'terms', loc.used(f), flush=True)
print('solved:', [(v, k, a.show(val) if len(val) < 30 else len(val)) for v, k, val in loc.sol])
print('free:', loc.freed)
