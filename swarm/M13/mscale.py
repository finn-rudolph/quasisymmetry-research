"""M13: per-m scaling between optima at matched relative radii x = rho/rho_max (spec3 json files).
usage: mscale.py FILE1 RMAX1 FILE2 RMAX2 [nhel]  -> per x: rms over n of the breaking in each m, ratio field1/field2,
and the implied exponent log(ratio)/log(RMAX1/RMAX2)."""
import sys, json, numpy as np
def load(fn):
    rows = [json.loads(l) for l in open(fn)]
    f = rows[-1]["file"]
    return {round(r["rho"], 6): r for x in rows if x["file"] == f for r in x["rows"]}, f
A, fa = load(sys.argv[1]); ra = float(sys.argv[2]); B, fb = load(sys.argv[3]); rb = float(sys.argv[4])
nhel = int(sys.argv[5]) if len(sys.argv) > 5 else 0
def perm(r):
    t = {}
    for d in (r["cos"], r["sin"]):
        for k, v in d.items():
            m, n = map(int, k.split(","))
            if n != nhel * m:
                t[m] = t.get(m, 0) + v * v
    return {m: np.sqrt(v) for m, v in t.items()}
print(fa, "/", fb, "  exponent = log(ratio)/log(%.3g)" % (ra / rb))
for rho_a in sorted(A):
    x = rho_a / ra
    cand = [k for k in B if abs(k / rb - x) < 1e-6]
    if not cand:
        continue
    pa, pb = perm(A[rho_a]), perm(B[cand[0]])
    s = "x %.3f tot %.1e/%.1e k %.2f |" % (x, A[rho_a]["rmsb"], B[cand[0]]["rmsb"], np.log(A[rho_a]["rmsb"] / B[cand[0]]["rmsb"]) / np.log(ra / rb))
    g1 = np.sqrt(sum(v * v for m, v in pa.items() if m >= 1)); g2 = np.sqrt(sum(v * v for m, v in pb.items() if m >= 1))
    s += " m>=1 %.1e/%.1e k %.2f |" % (g1, g2, np.log(g1 / g2) / np.log(ra / rb))
    for m in range(0, 7):
        if m in pa and m in pb and pb[m] > 0:
            s += " m%d %.1e k %.1f" % (m, pa[m], np.log(pa[m] / pb[m]) / np.log(ra / rb))
    print(s)
