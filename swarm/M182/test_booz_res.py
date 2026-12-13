"""Resolution check of the own Boozer transform: (mboz,nboz) = (40,24) vs (56,32) at s~0.5 and 0.8."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import data, direct, metrics
for name in sys.argv[1:]:
    for st in (0.5, 0.8):
        out = []
        for mb, nb in ((40, 24), (56, 32)):
            r = data.surfaces(name, [st], mboz=mb, nboz=nb)[0]
            d = direct.direct(r["rows"], r["iota"], r["N"], r["nfp"], pieces=((0.15, 0.85),))["pieces"][0]
            sc = metrics.Score(r["rows"], r["iota"], r["N"])
            q = metrics.qs_norms(r["rows"], r["N"], r["nfp"])
            out.append((np.sqrt(d["D2"]), np.sqrt(sc.value()[0]), q["Q1"], q["E"], d["nonsimple"], r["roundtrip_rel_rms"]))
        a, b = out
        print(f"{name} s={r['s']:.3f}: (40,24)->(56,32) rel change D_b {b[0]/a[0]-1:+.2e} D_lin {b[1]/a[1]-1:+.2e} Q1 {b[2]/a[2]-1:+.2e} E {b[3]/a[3]-1:+.2e} ns {a[4]},{b[4]} roundtrip {a[5]:.1e},{b[5]:.1e}", flush=True)
