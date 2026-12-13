"""Convergence of the direct value in (q nodes, tau nodes) on actual fields (eps=1), three pieces."""
import sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import data, direct
for name, st in [(a.split(":")[0], float(a.split(":")[1])) for a in sys.argv[1:]]:
    r = data.surfaces(name, [st])[0]
    ref = None
    for g in ((64, 16, 48, 512), (64, 32, 96, 1024), (64, 32, 192, 1024), (64, 64, 256, 1024), (64, 96, 384, 1024)):
        t = time.time(); d = direct.direct(r["rows"], r["iota"], r["N"], r["nfp"], grid=g)
        v = [p["D2"] for p in d["pieces"]]
        ref = v if ref is None else ref
        print(f"{name} s={r['s']:.3f} grid={g}: D_b pieces " + " ".join(f"{np.sqrt(x):.6e}" for x in v) +
              f" ns={[p['nonsimple'] for p in d['pieces']]} ({time.time()-t:.1f}s)", flush=True)
