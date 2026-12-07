"""M158: the quadrupole charts c, d (x not 0) and c0, d0 (x == 0), fan and decisions (curve_fan.py's machinery).

Exponents (m, d, g): POLE orders of x, l and of the quadrupole q (c or d) in units of nu(T); in the printout the third
coordinate is called w and the leading coefficient of q is called Z.  The slope row (engine2c.py) has several groups;
for m != 0 every cell needs a tie of two of them at the top, so the space is covered by the planes of all pairs
(generated here), each clipped to the region where its pair is on top; m = 0 is one more plane (the Euler group has
coefficient (m/2) L X, zero there).
Usage: swarm/sw run M158 swarm/M158/fan/refined_fan.py CHARTS STAGES OUT.json      e.g. c,d,c0,d0 "C3,L4_W11;W30,W31"
"""
import sys
import time
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL
import curve_fan as CF
import engine2c as E

charts = sys.argv[1].split(",")
stages = [s.split(",") for s in sys.argv[2].split(";")]
out = sys.argv[3] if len(sys.argv) > 3 else None
rows = [r for st in stages for r in st]
planes = []
for ch in charts:
    CF.G3[ch] = E.groups(ch, rows, log=lambda s: print(s, flush=True))
    S = CF.G3[ch]["S"]
    keys = sorted(S)
    print(f"[{ch}] slope keys: {keys}", flush=True)
    if ch.endswith("0"):
        nm = f"{ch}:all"
        CF.EXTRA[nm] = [(0, 1, 0, 0)]
        planes.append((nm, ch, ((0, 0, 0), (0, 1, 0), (0, 0, 1)), [], False, ("d", "w")))
        continue
    nm = f"{ch}:m0"
    CF.EXTRA[nm] = [(0, 1, 0, 0)]
    planes.append((nm, ch, ((0, 0, 0), (0, 1, 0), (0, 0, 1)), [], False, ("d", "w")))
    for i, k1 in enumerate(keys):
        for k2 in keys[i + 1:]:
            dk = [k1[j] - k2[j] for j in range(4)]      # dk0 + dk1 m + dk2 d + dk3 g = 0
            if dk[1:] == [0, 0, 0]:
                continue
            # solve for the last variable with a nonzero coefficient; the other two are the parameters
            piv = max(j for j in (1, 2, 3) if dk[j] != 0)
            par = [j for j in (1, 2, 3) if j != piv]
            mp = []
            for j in (1, 2, 3):
                if j == piv:
                    mp.append((Fr(-dk[0], dk[piv]), Fr(-dk[par[0]], dk[piv]), Fr(-dk[par[1]], dk[piv])))
                else:
                    mp.append((0, 1 if j == par[0] else 0, 1 if j == par[1] else 0))
            clips = [(k1, ko) for ko in keys if ko not in (k1, k2)]
            names_ = {1: "m", 2: "d", 3: "w"}
            planes.append((f"{ch}:{k1}={k2}", ch, tuple(mp), clips, True, (names_[par[0]], names_[par[1]])))
print(f"{len(planes)} planes", flush=True)
CF.main(stages, out, planes)
