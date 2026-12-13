"""Post hoc: quadrature resolution of both codes in the linear limit (eps small) on one surface."""
import sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import data, direct, metrics
name, st = sys.argv[1], float(sys.argv[2])
eps = float(sys.argv[3]) if len(sys.argv) > 3 else 1/256
r = data.surfaces(name, [st])[0]
w = r["iota"] - r["N"]
R = np.array(r["rows"]); k = R[:, 0] * r["N"] - R[:, 1]
amp = np.hypot(R[:, 2], R[:, 3]) / R[0, 2]
nu = np.abs(R[:, 0] + k / w)
print(name, f"s={r['s']:.3f} w={w:+.3f}; off-line amplitude-weighted max |nu|: {nu[(k!=0)&(amp>1e-5)].max():.1f}, l2 share of |nu|>40: "
      f"{np.sum((amp**2*k**2)[(k!=0)&(nu>40)])/np.sum((amp**2*k**2)[k!=0]):.3f}")
for nq, nb in ((128, 512), (256, 2048), (512, 4096)):
    t = time.time(); sc = metrics.Score(r["rows"], r["iota"], r["N"], nq=nq, nb=nb)
    print(f"  frozen nq={nq} nb={nb}: D_lin={np.sqrt(sc.value()[0]):.6e} ({time.time()-t:.0f}s)", flush=True)
for g in ((64, 16, 48, 512), (64, 64, 256, 1024), (64, 128, 512, 2048), (64, 128, 1024, 2048)):
    t = time.time(); d = direct.direct(r["rows"], r["iota"], r["N"], r["nfp"], grid=g, pieces=((0.15, 0.85),), scale_off=eps)["pieces"][0]
    print(f"  direct grid={g}: D_b/eps={np.sqrt(d['D2'])/eps:.6e} nonsimple={d['nonsimple']} ({time.time()-t:.0f}s)", flush=True)
