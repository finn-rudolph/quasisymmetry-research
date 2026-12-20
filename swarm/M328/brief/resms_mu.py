"""M297 referee. elimp residual with n kept: substitute I2 = W/n, write mu = n^4, eliminate everything but (mu, T).

usage: resms_mu.py pickle      (msolve -e over F_p; mu*smu = 1 and T*sT = 1 added)"""
import sys, os, pickle, time
sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx
from qslib import msolve
P = int(os.environ.get("QP", "65537"))
d = pickle.load(open(sys.argv[1], "rb"))
pv = d["pv"] + ["W"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
nh = G["n"] * G["h"] - 1
polys = []
for lab, s in d["res"]:
    f = eval(s.replace("^", "**"), {}, G)
    polys.append(f.compose(*[G["W"] * G["h"] if v == "I2" else G[v] for v in pv]) % nh)
used = [v for v in pv if v not in ("n", "h") and any(p.degrees()[pv.index(v)] for p in polys)]
vs = [v for v in used if v != "T"] + ["sT", "smu", "mu", "T"]
Rv = nmod_mpoly_ctx.get(vs, modulus=P)
Gv = dict(zip(vs, Rv.gens()))
ni, hi = pv.index("n"), pv.index("h")
out = []
for p in polys:
    dd = {}
    for m, c in p.to_dict().items():
        e = m[ni] - m[hi]
        assert e % 4 == 0 and e >= 0, e
        key = tuple((e // 4) if v == "mu" else (m[pv.index(v)] if v in pv else 0) for v in vs)
        dd[key] = (dd.get(key, 0) + int(c)) % P
    out.append(Rv.from_dict({k: v for k, v in dd.items() if v}))
out.append(Gv["T"] * Gv["sT"] - 1)
out.append(Gv["mu"] * Gv["smu"] - 1)
path = sys.argv[1].replace(".pkl", "_res_mu.ms")
msolve.write_input(path, out, P, vs)
print("wrote", path, vs, flush=True)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "1200")), mode="g2", elim=len(vs) - 2,
                        linalg=2, cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
print("msolve %.1fs" % (time.time() - t0), run.summary()[:300])
ans = run.answer
basis = getattr(ans, "basis", None) or ()
print("elimination ideal: %d generators" % len(basis))
for b in basis:
    print("  ", str(b)[:300], " ... (len %d)" % len(str(b)))
pickle.dump([str(b) for b in basis], open(path + ".basis.pkl", "wb"))
