"""M328 referee. The lane's curves (bJ pickle, vars g mu b J) at g = g0 mod p: elimination ideal in one variable.
usage: laneelim.py bJ_pickle labels g0(a/b or t:<residue of T>) p keep(mu|b)
Adds mu*smu - 1. Prints the univariate generator and its factor degrees; pickles its coefficient list."""
import sys, os, pickle, time
sys.path.insert(0, "."); sys.path.insert(0, "swarm/M328/review/code")
from flint import nmod_mpoly_ctx, nmod_poly
from qslib import msolve
d = pickle.load(open(sys.argv[1], "rb")); labs = sys.argv[2].split(","); P = int(sys.argv[4]); keep = sys.argv[5]
gs = sys.argv[3]
if gs.startswith("t:"):
    g0 = int(gs[2:]) ** 2 % P
else:
    a, b = map(int, gs.split("/")); g0 = a * pow(b, -1, P) % P
names = d["vars"]
others = [v for v in ("b", "J", "mu") if v != keep]
vs = others + ["smu", keep]
R = nmod_mpoly_ctx.get(vs, modulus=P); G = dict(zip(vs, R.gens()))
polys = []
for lab, qd in d["res"]:
    if lab not in labs:
        continue
    dd = {}
    for m, (a, b) in qd.items():
        e = dict(zip(names, m))
        key = tuple(e.get(v, 0) for v in vs)
        dd[key] = (dd.get(key, 0) + a * pow(b, -1, P) * pow(g0, e["g"], P)) % P
    polys.append(R.from_dict({k: v for k, v in dd.items() if v}))
polys.append(G["mu"] * G["smu"] - 1)
path = f"scratch/M328R_laneelim_{'_'.join(labs)}_{gs.replace('/', '_').replace(':', '')}_{P}_{keep}.ms"
msolve.write_input(path, polys, P, vs)
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "600")), mode="g2", elim=len(vs) - 1, linalg=2,
                        cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
print(run.summary()[:200])
for bb in (getattr(run.answer, "basis", None) or ()):
    f = eval(str(bb).replace("^", "**"), {}, G)
    if any(f.degrees()[i] for i in range(len(vs) - 1)):
        continue
    co = [0] * (f.degrees()[-1] + 1)
    for m, c in f.to_dict().items():
        co[m[-1]] = int(c)
    u = nmod_poly(co, P)
    print(f"{keep}-poly degree {u.degree()}; factor degrees", sorted([(x.degree(), e) for x, e in u.factor()[1]]))
    pickle.dump(co, open(path + ".poly.pkl", "wb"))
