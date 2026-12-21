"""M328 referee. Eliminate mu exactly with Im N3 (linear in mu, coefficient in Q[g]): K_l = Res_mu(N3i, l) for the
other four jet-chart curves; writes a bJ-style pickle (vars g mu b J, mu absent) for macaulay.py / certdeg.py.
usage: mu_elim.py bJ_pickle out_pickle"""
import sys, pickle
sys.path.insert(0, "swarm/M328/review/code")
from weil import fromdict, todict
from flint import fmpq_mpoly_ctx
d = pickle.load(open(sys.argv[1], "rb"))
R = fmpq_mpoly_ctx.get(d["vars"])
F = {l: fromdict(R, q) for l, q in d["res"]}
out = []
for l in ("M4r", "N4i", "M5r", "N5i"):
    k = F["N3i"].resultant(F[l], "mu")
    # remove the content in g (a polynomial in g alone), keep the primitive part
    print(l, len(k), k.degrees())
    out.append(("K" + l, todict(k)))
pickle.dump({"vars": d["vars"], "res": out}, open(sys.argv[2], "wb"))
