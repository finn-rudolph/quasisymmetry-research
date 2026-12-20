"""M328 brief. An elimpar residual at a fixed (T, n): msolve UNIT?, and the degrees of each residual equation.

usage: resfix.py pickle Tnum/Tden n"""
import sys, os, pickle
sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx
from qslib import msolve
P = int(os.environ.get("QP", "65537"))
d = pickle.load(open(sys.argv[1], "rb"))
a, b = map(int, sys.argv[2].split("/")); Tv = a * pow(b, -1, P) % P; nv = int(sys.argv[3])
pv = d["pv"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
polys = [eval(s.replace("^", "**"), {}, G) for _, s in d["res"]]
sub = {"T": R.constant(Tv), "n": R.constant(nv), "h": R.constant(pow(nv, -1, P))}
fix = [p.compose(*[sub.get(v, G[v]) for v in pv]) for p in polys]
used = [v for v in pv if any(p.degrees()[pv.index(v)] for p in fix)]
print("unknowns", used)
for (l, _), p in zip(d["res"], fix):
    print(l, "terms", len(p), "degrees", {v: p.degrees()[pv.index(v)] for v in used}, "total", p.total_degree())
Rv = nmod_mpoly_ctx.get(used, modulus=P)
Gv = dict(zip(used, Rv.gens()))
out = [p.compose(*[Gv.get(v, R.constant(0)) if v in Gv else R.constant(0) for v in pv]) if False else
       Rv.from_dict({tuple(m[pv.index(v)] for v in used): c for m, c in p.to_dict().items()}) for p in fix]
path = sys.argv[1].replace(".pkl", "_fix.ms")
msolve.write_input(path, out, P, used)
run = msolve.run_msolve(path, timeout=300, mode="g2", linalg=2, cores="12-13", max_rss_gb=2.5,
                        executable="/usr/bin/msolve", require_pass=False)
print("msolve:", run.summary()[:200])
print("basis:", [str(g)[:300] for g in (run.answer.basis or ())][:8])
