"""M297 referee. How does n enter the elimp residual?  Substitute I2 = W/n (X151's W = n I) and list n-exponents.

usage: ndep.py pickle"""
import sys, pickle, os
from flint import nmod_mpoly_ctx
P = int(os.environ.get("QP", "65537"))
d = pickle.load(open(sys.argv[1], "rb"))
pv = d["pv"] + ["W"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
nh = G["n"] * G["h"] - 1
for lab, s in d["res"]:
    f = eval(s.replace("^", "**"), {}, G)
    g = f.compose(*[G["W"] * G["h"] if v == "I2" else G[v] for v in pv]) % nh
    ni, hi = pv.index("n"), pv.index("h")
    ex = sorted({(m[ni] - m[hi]) for m in g.to_dict()})
    print(lab, "terms", len(g), "net n-exponents", ex)
