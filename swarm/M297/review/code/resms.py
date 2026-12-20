"""M297. Eliminate an elimp residual to T with msolve (char p): writes the input, runs -e k, prints the answer."""
import sys, os, pickle, time
sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx
from qslib import msolve
import os
P = int(os.environ.get('QP', '65537'))
d = pickle.load(open(sys.argv[1], "rb"))
setn = len(sys.argv) > 2 and sys.argv[2] == "n1"
pv = d["pv"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
polys = [eval(s.replace("^", "**"), {}, G) for _, s in d["res"]]
NV = int(os.environ.get("NVAL", "1"))
if setn:
    polys = [p.compose(*[R.constant(NV) if v == "n" else R.constant(pow(NV, -1, P)) if v == "h" else G[v] for v in pv]) for p in polys]
used = [v for v in pv if any(p.degrees()[pv.index(v)] for p in polys)]
vs = [v for v in used if v != "T"] + ["sT", "T"]
Rv = nmod_mpoly_ctx.get(vs, modulus=P)
Gv = dict(zip(vs, Rv.gens()))
out = [p.compose(*[Gv[v] if v in Gv else Rv.constant(1) for v in pv]) for p in polys]
out.append(Gv["T"] * Gv["sT"] - 1)
if "n" in vs and "h" in vs:
    out.append(Gv["n"] * Gv["h"] - 1)
path = sys.argv[1].replace(".pkl", "_res%s.ms" % (("_n%d" % NV) if setn else ""))
msolve.write_input(path, out, P, vs)
print("wrote", path, vs, flush=True)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "500")), mode="g2", elim=len(vs) - 1,
                        linalg=2, cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
print("msolve %.1fs" % (time.time() - t0), run.summary()[:300])
print("answer:", str(run.answer)[:4000])
