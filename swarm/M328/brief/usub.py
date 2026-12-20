"""M328 brief. In an elimpar residual (T, n symbolic), substitute e22 = u + (3/2) e04 - (1/8) pp2 and list what remains.

usage: usub.py pickle"""
import sys, os, pickle
sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx
P = int(os.environ.get("QP", "65537"))
d = pickle.load(open(sys.argv[1], "rb"))
pv = d["pv"] + ["u"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
nh = G["n"] * G["h"] - 1
e22 = G["u"] + R.constant(3 * pow(2, -1, P) % P) * G["e04"] - R.constant(pow(8, -1, P)) * G["pp2"]
for lab, s in d["res"]:
    f = eval(s.replace("^", "**"), {}, G)
    g = f.compose(*[e22 if v == "e22" else G[v] for v in pv]) % nh
    used = {v: g.degrees()[pv.index(v)] for v in pv if g.degrees()[pv.index(v)]}
    ni, hi = pv.index("n"), pv.index("h")
    print(lab, "terms", len(f), "->", len(g), "degrees", used, "net n-exponents", sorted({m[ni] - m[hi] for m in g.to_dict()})[:12])
