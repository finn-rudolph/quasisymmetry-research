"""Referee check (M291): E and eps_B of M13's validated floor spectra, with the amplitudes as stored.
swarm/M13/spec3.py line 87 stores cos/sin amplitudes ALREADY divided by b00 (cosd = v / b00); the row's B00 is
b00 itself (0.907 QA, 0.797 QH). m13_E.py and design.py Part A divide by B00 a second time.
This script prints E, eps_B = |b_(1,nhel)| and E/eps^4, E/eps^3 at the outermost optimised line, both ways.
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/review/m13_E_ref.py > swarm/M291/review/m13_E_ref.txt"""
import json, os
import numpy as np
M13 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "M13")
runs = [("spec_B2b.jsonl", 2, 0, 0.3, 0), ("spec_W15b.jsonl", 2, 0, 0.15, 0), ("spec_W075end.jsonl", 2, 0, 0.075, 0),
        ("spec_W0375end.jsonl", 2, 0, 0.0375, 0), ("spec_QH_H1.jsonl", 4, 1, 0.5, 0), ("spec_QW125.jsonl", 4, 1, 0.125, 0)]
print("run                 rho_max  B00     | as stored: E        eps_B    E/eps^4  E/eps^3  E/rho^4 | double-div: E/eps^4  E/eps^3")
for f, nfp, nhel, rmax, blk in runs:
    lines = [json.loads(l) for l in open(os.path.join(M13, f))]
    d = lines[blk]
    rows = [r for r in d["rows"] if r["rho"] <= rmax * (1 + 1e-9)]
    r = max(rows, key=lambda x: x["rho"])
    N = nfp * nhel
    out = {}
    for lab, scale in (("stored", 1.0), ("double", 1.0 / r["B00"])):
        e2 = 0.0
        for part in ("cos", "sin"):
            for k, c in r.get(part, {}).items():
                m, n = map(int, k.split(","))
                if nfp * n == N * m:
                    continue
                b = c * scale
                e2 += (N * m - nfp * n) ** 2 * b * b / 2
        E = np.sqrt(e2); eps = abs(r["cos"][f"1,{nhel}"]) * scale
        out[lab] = (E, eps)
    E, eps = out["stored"]; E2, eps2 = out["double"]
    print(f"{f:20s} {rmax:<7} {r['B00']:.4f}  | {E:.3e}  {eps:.4f}  {E/eps**4:7.3f}  {E/eps**3:7.3f}  {E/rmax**4:.3e} |"
          f" {E2/eps2**4:7.3f}  {E2/eps2**3:7.3f}")
