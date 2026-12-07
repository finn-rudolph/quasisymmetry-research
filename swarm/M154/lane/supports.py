"""M154: supports of the raw rows in the face engine (X78 continuation referee's own_engine.py).
For each polarized row: for each T-layer i (relative to the first nonzero layer) the set of (Z-degree, b-degree)
of its monomials, at h = 0.  Purpose: the order of a term at a sub-wall prime (Z = T z of order eps = 1 - w)
is i + j*eps; check that every term beyond the wall face (layer 0) has order >= (1 + eps) above the row's own
leading term, and find each row's leading Z-degree.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
from own_engine import load_raw, polarized, make_face, evaluate

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
WITH_H = len(sys.argv) > 2 and sys.argv[2] == "h"   # include the monomials that contain h_F
raw = load_raw()
pol = polarized(raw)
ctx = make_face(N=N)
names = ctx["R"].names()
iZ = [names.index(f"Z{k}") for k in range(9)]
ib = names.index("b")
ih = names.index("h")
keys = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]
parity = {}
for key in keys:
    s = evaluate(ctx, raw, pol[key])
    k0 = next(i for i, c in enumerate(s.c) if c)
    print(key, "nominal", s.m, "first layer", k0)
    for i in range(k0, N + 1):
        c = s.c[i]
        sup = {}
        for ex, co in c.to_dict().items():
            if ex[ih] and not WITH_H:
                continue
            zd = sum(ex[j] for j in iZ)
            sup.setdefault((zd, ex[ib]), 0)
            sup[(zd, ex[ib])] += 1
        print("   layer", i - k0, sorted(sup.items()))
        par = {(i - k0 + zd) % 2 for (zd, bd) in sup}
        assert len(par) <= 1, (key, i, par)
        parity.setdefault(key, set()).update(par)
print("parity of (layer + Z-degree) per row:", {k: sorted(v) for k, v in parity.items()})
assert all(len(v) == 1 for v in parity.values())
print("every row has one parity of (T-layer + Z-degree): in an even row every layer-1 term has odd Z-degree")
