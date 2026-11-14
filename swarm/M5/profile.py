"""Radial structure of the residual Boozer breaking (M5): reads json lines written by spec2.py (amp = all mode
amplitudes / B00 per line) and, for the largest breaking modes, prints b_mn(s) and the local power p in b ~ s^p
between consecutive lines.  A near-axis obstruction at order k shows as modes with b ~ s^k and m <= k, m = k mod 2.
usage: profile.py JSONFILE [entry index, default -1] [nhel]"""
import sys, json, numpy as np
rows = [json.loads(l) for l in open(sys.argv[1])]
e = rows[int(sys.argv[2]) if len(sys.argv) > 2 else -1]
nhel = int(sys.argv[3]) if len(sys.argv) > 3 else 0
R = sorted(e["rows"], key=lambda r: r["s"])
s = np.array([r["s"] for r in R])
keys = set()
for r in R:
    for k, v in r["amp"].items():
        m, n = map(int, k.split(","))
        if n != nhel * m:
            keys.add(k)
amp = {k: np.array([r["amp"].get(k, 0.0) for r in R]) for k in keys}
top = sorted(keys, key=lambda k: -np.max(amp[k]))[:10]
print(e["file"], "transits", e["ntr"])
print("s:        " + " ".join("%8.3f" % v for v in s))
print("rms brk:  " + " ".join("%8.1e" % r["rmsb"] for r in R))
for k in top:
    a = amp[k]
    p = np.log(a[1:] / np.maximum(a[:-1], 1e-30)) / np.log(s[1:] / s[:-1])
    print("(%5s): " % k + " ".join("%8.1e" % v for v in a) + " | p " + " ".join("%5.1f" % v for v in p))
