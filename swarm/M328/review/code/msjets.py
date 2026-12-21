"""M328. Elimination ideal in F_p[n, T] of the residual in the jet chart (b02, X2r, U3r), msolve -e.
usage: msjets.py elim0_pickle labels p"""
import sys, os, pickle, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx
from qslib import msolve
d = pickle.load(open(sys.argv[1], "rb")); labs = sys.argv[2].split(","); P = int(sys.argv[3])
names = d["vars"]
unk = sorted({v for l, q in d["res"] if l in labs for m in q for v, e in zip(names, m) if e and v not in ("T", "n", "h")}, key=names.index)
vs = unk + ["h", "sT", "n", "T"]
Rp = nmod_mpoly_ctx.get(vs, modulus=P); Gp = dict(zip(vs, Rp.gens()))
polys = []
for l, q in d["res"]:
    if l not in labs:
        continue
    dd = {}
    for m, (a, b) in q.items():
        e = dict(zip(names, m)); key = tuple(e.get(v, 0) for v in vs)
        dd[key] = (dd.get(key, 0) + a * pow(b, -1, P)) % P
    polys.append(Rp.from_dict({k: v for k, v in dd.items() if v}))
polys += [Gp["n"] * Gp["h"] - 1, Gp["T"] * Gp["sT"] - 1]
path = f"scratch/M328R_msjets_{len(labs)}_{P}.ms"
msolve.write_input(path, polys, P, vs)
t0 = time.time()
run = msolve.run_msolve(path, timeout=300, mode="g2", elim=len(unk) + 2, linalg=2, cores="12-13", max_rss_gb=2.5,
                        executable="/usr/bin/msolve", require_pass=False)
print("unknowns", unk, "msolve %.1fs" % (time.time() - t0), run.summary()[:200])
Rk = nmod_mpoly_ctx.get(["n", "T"], modulus=P)
for b in (getattr(run.answer, "basis", None) or ()):
    f = eval(str(b).replace("^", "**"), {}, Gp)
    if any(f.degrees()[vs.index(v)] for v in unk + ["h", "sT"]):
        continue
    f = Rk.from_dict({(m[vs.index("n")], m[vs.index("T")]): c for m, c in f.to_dict().items()})
    print("  element degrees (n,T)", f.degrees(), "factors:", [(str(x)[:60], e) for x, e in f.factor()[1]])
