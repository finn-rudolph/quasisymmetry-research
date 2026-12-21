"""M328. Rewrite a residual in two unknowns (b02 and V) over Q[g, mu]: J := n^w V, mu = n^4, g = T^2.
usage: conv2.py elim0_pickle V w   -> <pickle>_bJ.pkl (vars g mu b J), as coefs.py"""
import sys, pickle
sys.path.insert(0, "swarm/M328/review/code")
from weil import todict
from flint import fmpq_mpoly_ctx, fmpq
d = pickle.load(open(sys.argv[1], "rb")); names = d["vars"]; V = sys.argv[2]; w = int(sys.argv[3])
ti, ni, hi, bi, vi = [names.index(v) for v in ("T", "n", "h", "b02", V)]
Rg = fmpq_mpoly_ctx.get(["g", "mu", "b", "J"])
out = []
for lab, qd in d["res"]:
    tmin = min(m[ti] for m in qd)
    dd = {}
    for m, c in qd.items():
        e = m[ni] - m[hi] - w * m[vi]
        assert e % 4 == 0 and e >= 0 and (m[ti] - tmin) % 2 == 0, (lab, m)
        key = ((m[ti] - tmin) // 2, e // 4, m[bi], m[vi])
        dd[key] = dd.get(key, fmpq(0)) + fmpq(*c)
    f = Rg.from_dict({k: v for k, v in dd.items() if v})
    out.append((lab, f))
    mx = max(max(abs(int(c.p)), int(c.q)) for c in f.coeffs())
    print(lab, "terms", len(f), "degrees g,mu,b,J", f.degrees(), "digits", len(str(mx)))
pickle.dump({"vars": list(Rg.names()), "res": [(l, todict(f)) for l, f in out]},
            open(sys.argv[1].replace(".pkl", "_bJ.pkl"), "wb"))
