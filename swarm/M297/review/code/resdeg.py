import sys, pickle
from flint import nmod_mpoly_ctx
d = pickle.load(open(sys.argv[1], "rb"))
pv = d["pv"]
R = nmod_mpoly_ctx.get(pv, modulus=65537)
G = dict(zip(pv, R.gens()))
for lab, s in d["res"]:
    f = eval(s.replace("^", "**"), {}, G)
    print(lab, len(f), {nm: dd for nm, dd in zip(pv, f.degrees()) if dd})
