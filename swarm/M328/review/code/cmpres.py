"""M328 referee. Compare two elim0 residual pickles label by label: equal, equal up to a scalar, or the size of
the difference and whether the difference lies in the ideal of the other residual curves (gcd test only).
usage: cmpres.py a.pkl b.pkl"""
import sys, pickle
sys.path.insert(0, "swarm/M328/review/code")
from weil import fromdict
from flint import fmpq_mpoly_ctx
A = pickle.load(open(sys.argv[1], "rb")); B = pickle.load(open(sys.argv[2], "rb"))
R = fmpq_mpoly_ctx.get(A["vars"])
fa = {l: fromdict(R, q) for l, q in A["res"]}
fb = {l: fromdict(R, q) for l, q in B["res"]}
for l in fa:
    x, y = fa[l], fb.get(l)
    if y is None:
        print(l, "missing in b"); continue
    if x == y:
        print(l, "identical", len(x)); continue
    g = x.gcd(y)
    print(l, "differ: terms", len(x), len(y), "gcd terms", len(g), "gcd", str(g)[:200])
    q, r = divmod(x, y)
    print("   x/y:", str(q)[:200], "rem terms", len(r))
    d = x - y
    print("   diff terms", len(d), "degrees", dict(zip(R.names(), d.degrees())))
