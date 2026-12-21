"""M328. Elimination ideal in (g, mu) of the reflection-symmetric residual curves, mod p (msolve -e).

usage: ms5.py bJ_pickle labels p [extra-guards]
Curves in (b, J) = (b02, n*I4) over Q[g, mu]; adds g*sg - 1 and mu*smu - 1; eliminates b, J, sg, smu.
Prints the generators of the elimination ideal in F_p[mu, g] (msolve order: last variables kept)."""
import sys, os, pickle, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from weil import fromdict
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, fmpq
from qslib import msolve
d = pickle.load(open(sys.argv[1], "rb"))
labs = sys.argv[2].split(",")
P = int(sys.argv[3])
names = d["vars"]  # g mu b J
vs = ["b", "J", "sg", "smu", "mu", "g"]
Rp = nmod_mpoly_ctx.get(vs, modulus=P)
Gp = dict(zip(vs, Rp.gens()))
polys = []
for lab, qd in d["res"]:
    if lab not in labs:
        continue
    dd = {}
    for m, (a, b) in qd.items():
        e = dict(zip(names, m))
        assert b % P
        key = tuple(e.get(v, 0) for v in vs)
        dd[key] = (dd.get(key, 0) + a * pow(b, -1, P)) % P
    polys.append(Rp.from_dict({k: v for k, v in dd.items() if v}))
polys.append(Gp["g"] * Gp["sg"] - 1)
polys.append(Gp["mu"] * Gp["smu"] - 1)
path = f"scratch/M328R_ms5_{'_'.join(labs)}_{P}.ms"
msolve.write_input(path, polys, P, vs)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "500")), mode="g2", elim=4, linalg=2,
                        cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
print("msolve %.1fs" % (time.time() - t0), run.summary()[:300], flush=True)
basis = list(getattr(run.answer, "basis", None) or ())
print("generators:", len(basis))
Rk = nmod_mpoly_ctx.get(["mu", "g"], modulus=P)
gens = []
for b in basis:
    s = str(b)
    f = eval(s.replace("^", "**"), {}, Gp)
    if any(f.degrees()[vs.index(v)] for v in ("b", "J", "sg", "smu")):
        print("  (element with eliminated variables, skipped)", f.degrees())
        continue
    f = Rk.from_dict({(m[4], m[5]): c for m, c in f.to_dict().items()})
    gens.append(f)
    print("  degrees (mu, g):", f.degrees(), "terms", len(f))
if gens:
    from functools import reduce
    gg = reduce(lambda a, b: a.gcd(b), gens)
    print("gcd degrees", gg.degrees(), "factors:", [(str(x)[:120], e) for x, e in gg.factor()[1]])
    for f in gens[:3]:
        print("  factors of a generator:", [(x.degrees(), e, str(x)[:100]) for x, e in f.factor()[1]])
pickle.dump([str(f) for f in gens], open(path + ".gens.pkl", "wb"))
