"""M299. Print g1 (C32 reduced by the Q2 flow) collected by powers of v = w1, and the top-weight parts of g1, g2, X g1."""
import sys, pickle
sys.path.insert(0, "swarm/M299")
import rows as R
import reduce as RD
from flint import fmpq_mpoly

rows = R.load()
F, X, g1, g2 = RD.reduce_rows(rows, False)
print("F =", F)
print()
cf = R.coeffs_in(g1, "w1")
for d in sorted(cf):
    print(f"g1, coefficient of v^{d} ({len(cf[d])} terms):\n   {cf[d]}\n")
for nm, f in (("g1", g1), ("g2", g2), ("Xg1", X(g1))):
    wt, tp = RD.top(f)
    print(f"top part of {nm} (weight {wt}, {len(tp)} terms): {tp}\n")
    bw = RD.by_weight(f)
    wts = sorted(bw, reverse=True)
    if len(wts) > 1:
        print(f"   next part (weight {wts[1]}, {len(bw[wts[1]])} terms): {str(bw[wts[1]])[:1500]}\n")
