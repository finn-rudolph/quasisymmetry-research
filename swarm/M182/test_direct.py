"""Synthetic checks of direct.py against the frozen score (small perturbations) and internal checks."""
import json, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "frozen"))
import direct, metric

ex = json.loads((HERE.parent / "X166" / "example.json").read_text())
rows, iota, N = ex["modes"], ex["iota"], ex["N"]
nfp = ex.get("nfp", 1)
print("example:", len(rows), "rows, iota", iota, "N", N, "nfp", nfp)
K = metric.build(metric.from_real(rows), iota, N, (0.15, 0.85), 128, 512)
D2lin = K.cost_gradient()[0]
print("frozen D_lin =", np.sqrt(D2lin), " P_s =", K.probability)
for eps in (1.0, 1 / 8, 1 / 64):
    for grid in ("base", "refined"):
        r = direct.direct(rows, iota, N, nfp, grid=grid, pieces=((0.15, 0.85),), scale_off=eps)
        p = r["pieces"][0]
        print(f"eps={eps:.5f} {grid:8s} D_b/eps={np.sqrt(p['D2'])/eps:.8e} ratio_to_lin={np.sqrt(p['D2']/D2lin)/eps:.6f} "
              f"P={p['P']:.6f} fft_rel={p['fft_rel']:.1e} nonsimple={p['nonsimple']} clipped={p['clipped']} "
              f"rootres={p['root_res']:.1e} t={r['seconds']:.2f}s")
# exact QS: drop off-line rows
qs = [r_ for r_ in rows if r_[0] * N == r_[1]]
r = direct.direct(qs, iota, N, nfp, pieces=((0.15, 0.85),))
print("exact QS D2 =", r["pieces"][0]["D2"])
