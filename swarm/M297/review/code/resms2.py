"""M297. Unit test (msolve, F_p, exact linear algebra) of a two25/two21 residual pickle (over Q with j).

usage: resms2.py pickle nonzero1,nonzero2,...   (each listed variable v gets v*s_v-1); n=h=1 (scaling)."""
import sys, os, time, pickle
sys.set_int_max_str_digits(0)
sys.path.insert(0, ".")
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx
from qslib import msolve
P, JV = 65537, 256
res = pickle.load(open(sys.argv[1], "rb"))
nz = [v for v in (sys.argv[2].split(",") if len(sys.argv) > 2 else []) if v]
import re
names = sorted({w for _, s in res for w in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", s)} | {"j", "n", "h"})
Rq = fmpq_mpoly_ctx.get(names)
Gq = dict(zip(names, Rq.gens()))
from flint import fmpq
polys = [eval(re.sub(r"(\d+)/(\d+)", r"fmpq(\1,\2)", s.replace("^", "**")), {"fmpq": fmpq}, Gq) for _, s in res]
vs = [v for v in names if v not in ("j", "n", "h")] + ["s_" + v for v in nz]
Rp = nmod_mpoly_ctx.get(vs, modulus=P)
Gp = dict(zip(vs, Rp.gens()))
out = []
for f in polys:
    d = {}
    for mono, c in f.to_dict().items():
        e = dict(zip(names, map(int, mono)))
        co = int(c.p) * pow(int(c.q), -1, P) % P * pow(JV, e.get("j", 0), P) % P
        key = tuple(e.get(v, 0) for v in vs)
        d[key] = (d.get(key, 0) + co) % P
    g = Rp.from_dict({k: v for k, v in d.items() if v})
    if g:
        out.append(g)
for v in nz:
    if v in Gp:
        out.append(Gp[v] * Gp["s_" + v] - 1)
path = sys.argv[1].replace(".pkl", "_unit.ms")
msolve.write_input(path, out, P, vs)
print("wrote", path, len(out), "equations", vs, flush=True)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "500")), mode="g2", linalg=2, cores="12-13",
                        max_rss_gb=2.0, executable="/usr/bin/msolve", require_pass=False)
print("msolve %.1fs" % (time.time() - t0), run.summary()[:300])
print("answer:", str(run.answer)[:600])
