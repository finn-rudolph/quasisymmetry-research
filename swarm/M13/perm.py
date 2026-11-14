"""M13: per-line breaking content by poloidal number m from spec3 json (all entries of the last field file merged).
usage: perm.py JSONFILE [field-file substring]"""
import sys, json, numpy as np
rows = [json.loads(l) for l in open(sys.argv[1])]
f = rows[-1]["file"] if len(sys.argv) < 3 else [r["file"] for r in rows if sys.argv[2] in r["file"]][-1]
R = sorted([r for x in rows if x["file"] == f for r in x["rows"]], key=lambda r: r["rho"])
nhel = rows[-1].get("nhel", 0)
print(f)
for r in R:
    tot = {}
    for d in (r["cos"], r["sin"]):
        for k, v in d.items():
            m, n = map(int, k.split(","))
            if n != nhel * m:
                tot[m] = tot.get(m, 0) + v * v
    print("rho %.4f iota %.7f rms %.2e | " % (r["rho"], r["iota"], r["rmsb"]) + " ".join("%d:%.1e" % (m, np.sqrt(tot[m])) for m in sorted(tot) if tot[m] > 1e-24) + " | res %.0e" % r["res"])
