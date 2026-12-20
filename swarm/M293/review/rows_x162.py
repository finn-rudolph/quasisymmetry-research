"""Referee of M293. Second exporter for the particular rows with shear.

X162's Cartesian disk (an independent derivation, b29712d1) with plateau=False keeps j2 (and c03) free and has no
transported kernel. Its reduced rows Q,C,M,N,A,B (X151's multipliers) are compared, as polynomials, with the rows
M293's engines use: X151's load(3) (Q,C,M from cached(), C43,C42,Q4 from X151/scratch).
Then the same disk with j2 free AND the cubic kernel (a3,b3,c3,d3) added: the pair parts of N,A,B against
X158 theorem.md (1), and whether they contain j2.
"""
import sys, time
t0 = time.time()
sys.path.insert(0, "swarm/X162")
import cartesian as X
sys.path.insert(0, "swarm/X151")
from spin_series import load

r, F = load(3)
src = X.raw(4, plateau=False)
tab = X.reduced(src, width=6)
print("X162 (plateau=False) reduced:", {s: len(f) for s, f in tab.items()}, "%.0f s" % (time.time() - t0), flush=True)
used = set()
for f in tab.values():
    used |= {s for s, d in zip(X.names, f.degrees()) if d > 0}
print("variables in X162 rows:", sorted(used), flush=True)
missing = [s for s in used if s not in r.names]
assert not missing, missing
mp = [r.g[s] if s in r.g else r.zero for s in X.names]
alias = dict(Q="Q", C="C", M="M", N="C43", A="C42", B="Q4")
for s, f in tab.items():
    g = f.compose(*mp)
    g = r.red(g) if hasattr(r, "red") else g
    ref = F[alias[s]]
    res = g - ref
    vs = sorted({v for v, d in zip(r.names, ref.degrees()) if d > 0} - used)
    print(s, "X162", len(g), "X151", len(ref), "residual terms", len(res),
          "| X151-only variables:", vs, flush=True)
    if res:
        print("   residual (first 600 chars):", str(res)[:600], flush=True)
print("done %.0f s" % (time.time() - t0))
