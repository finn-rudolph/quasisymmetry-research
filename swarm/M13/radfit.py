"""M13: order-resolved Boozer breaking. Reads spec3.py json lines (signed cosine amplitudes b_mn(rho)/B00 on
axis-relative lines) and fits every breaking mode by powers of rho:  b_mn(rho) = sum_{j=m}^{m+P-1} beta_j rho^j
(a mode with poloidal number m starts at order m near a regular axis; rho is the outboard distance / Delta at
phi = 0, an analytic function of the flux radius, so all powers j >= m are allowed).  Prints the largest modes
with their beta_j and fit residual, and per order j the rms over modes of beta_j rho^j at rho = RHO_EVAL.
usage: radfit.py JSONFILE [entry or "all" (default: merge all entries of the last file)] [P, default 5] [rho_fit_max, default 1] [RHO_EVAL, default .3]"""
import sys, json, numpy as np
rows = [json.loads(l) for l in open(sys.argv[1])]
sel = sys.argv[2] if len(sys.argv) > 2 else "all"
if sel == "all":                                           # merge every entry of the last entry's field file
    e = dict(rows[-1]); e["rows"] = [r for x in rows if x["file"] == e["file"] for r in x["rows"]]
else:
    e = rows[int(sel)]
P = int(sys.argv[3]) if len(sys.argv) > 3 else 5
rmax = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
rev = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3
nhel = e.get("nhel", 0)
R = sorted([r for r in e["rows"] if r["rho"] <= rmax + 1e-12], key=lambda r: r["rho"])
rho = np.array([r["rho"] for r in R])
keys = [k for k in R[0]["cos"] if int(k.split(",")[1]) != nhel * int(k.split(",")[0])]
B = {k: np.array([r["cos"].get(k, 0.0) for r in R]) for k in keys}
print(f"{e['file']}  lines {len(rho)} rho {rho.min():.3f}..{rho.max():.3f}  P {P}  max|sin| {max(r['smax'] for r in R):.0e}")
print("rms breaking: " + " ".join("%.3f:%.1e" % (r["rho"], r["rmsb"]) for r in R))
fits = {}
for k in keys:
    m = int(k.split(",")[0])
    pw = np.arange(m, m + P)
    A = rho[:, None] ** pw[None]
    sc = np.max(np.abs(A), 0)
    co, *_ = np.linalg.lstsq(A / sc, B[k], rcond=None)
    co = co / sc
    res = np.sqrt(np.mean((A @ co - B[k]) ** 2))
    fits[k] = (pw, co, res)
top = sorted(keys, key=lambda k: -np.max(np.abs(B[k])))[:12]
for k in top:
    pw, co, res = fits[k]
    print("(%5s) max %.1e | " % (k, np.max(np.abs(B[k]))) + " ".join("r^%d %+.2e" % (p, c) for p, c in zip(pw, co)) + " | fit res %.0e" % res)
J = max(int(k.split(",")[0]) for k in keys) + P
agg = np.zeros(J)
for k in keys:
    pw, co, res = fits[k]
    for p, c in zip(pw, co):
        agg[p] += (c * rev ** p) ** 2
print(f"per order j, rms over modes of beta_j rho^j at rho = {rev}: " + " ".join("%d:%.1e" % (j, np.sqrt(v)) for j, v in enumerate(agg) if v > 0))
print("max fit residual over modes %.1e" % max(f[2] for f in fits.values()))
