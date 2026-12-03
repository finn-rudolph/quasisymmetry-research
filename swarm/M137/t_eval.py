import time, sys
sys.path.insert(0, __file__.rsplit('/',1)[0])
t0=time.time()
import bspec
E = bspec.make()
S = E.all_rows()
print(f"rows {time.time()-t0:.1f}s", {n: len(f) for n, f in S.items()})
for n in ("C3","L4_W11","P","N"):
    g = E.groups(S[n]); print(n, len(g))
