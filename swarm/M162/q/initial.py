"""M162: initial forms of the 24 radial rows at q under weights on (z, h, x=u, v, eta), profiles symbolic.

For each row: its lowest weight, the constants present at that weight, and per constant the lowest weight at which
it occurs.  Also: the first h-layer (h^1) at x = v = eta = 0 -- which constants occur, at which z-powers.
Usage: swarm/sw run M162 swarm/M162/q/initial.py WZ WH WX WV WE [kzero]
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

a = sys.argv[1:]
kzero = "kzero" in a
WZ, WH, WX, WV, WE = (int(x) for x in a[:5])
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, 3, 5, kzero)
names = IF.CTX.names()
params = names[2:]
print(f"weights z:{WZ} h:{WH} x:{WX} v:{WV} eta:{WE}; {'k = 0' if kzero else 'k free'} [{time.time()-t0:.0f}s]")
for i, row in enumerate(rows):
    lo, first, atlow = None, {}, set()
    terms = []
    for (u, v, e), p in row.items():
        for m, c in zip(p.monoms(), p.coeffs()):
            w = int(WZ * m[0] + WH * m[1] + WX * u + WV * v + WE * e)
            cs = tuple(nm for j, nm in enumerate(params) if m[2 + j])
            terms.append((w, cs))
    lo = min(w for w, _ in terms)
    for w, cs in terms:
        for nm in cs:
            first[nm] = min(first.get(nm, 99), w)
        if w == lo:
            atlow |= set(cs)
    print(f"row {i:2d}: lowest {lo:3d}; constants at lowest {sorted(atlow)}; first: " +
          ", ".join(f"{k}:{v - lo:+d}" for k, v in sorted(first.items(), key=lambda kv: kv[1])), flush=True)
