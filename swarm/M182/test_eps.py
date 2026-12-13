"""Post hoc: epsilon-scaling on a non-symmetric QA surface, to separate nonlinearity from a convention error."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import data, direct, metrics
name, st = sys.argv[1], float(sys.argv[2])
r = data.surfaces(name, [st])[0]
sc = metrics.Score(r["rows"], r["iota"], r["N"])
lin = sc.value()[0]
print(name, f"s={r['s']:.3f}", "D_lin", np.sqrt(lin))
for eps in (1/16, 1/64, 1/256, 1/1024):
    d = direct.direct(r["rows"], r["iota"], r["N"], r["nfp"], pieces=((0.15, 0.85),), scale_off=eps)["pieces"][0]
    print(f"  eps={eps:.6f} Db/(eps Dlin)={np.sqrt(d['D2']/lin)/eps:.6f} nonsimple={d['nonsimple']} fft={d['fft_rel']:.1e}")
# symmetric part only (drop sine terms): does the discrepancy persist?
rs = [[m, n, c, 0.0] for m, n, c, s in r["rows"]]
sc2 = metrics.Score(rs, r["iota"], r["N"])
lin2 = sc2.value()[0]
for eps in (1/64, 1/256):
    d = direct.direct(rs, r["iota"], r["N"], r["nfp"], pieces=((0.15, 0.85),), scale_off=eps)["pieces"][0]
    print(f"  cos-only eps={eps:.6f} Db/(eps Dlin)={np.sqrt(d['D2']/lin2)/eps:.6f} nonsimple={d['nonsimple']}")
