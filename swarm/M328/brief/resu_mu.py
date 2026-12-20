"""M328 brief. Right-parity residual of 21 in the two unknowns (W, u), W = n I2, u = e22 - (3/2) e04 + (1/8) pp2,
with mu = n^4 symbolic: eliminate (W, u) with msolve -e; prints the elimination ideal in (mu, T).

usage: resu_mu.py pickle labels(comma-separated, e.g. N3i,M4r,N4i,M5r)"""
import sys, os, pickle, time
sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx
from qslib import msolve
P = int(os.environ.get("QP", "65537"))
d = pickle.load(open(sys.argv[1], "rb"))
labs = sys.argv[2].split(",")
pv = d["pv"] + ["W", "u"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
nh = G["n"] * G["h"] - 1
e22 = G["u"] + R.constant(3 * pow(2, -1, P) % P) * G["e04"] - R.constant(pow(8, -1, P)) * G["pp2"]
polys = []
for lab, s in d["res"]:
    if lab not in labs:
        continue
    f = eval(s.replace("^", "**"), {}, G)
    g = f.compose(*[e22 if v == "e22" else G["W"] * G["h"] if v == "I2" else G[v] for v in pv]) % nh
    polys.append((lab, g))
vs = ["W", "u", "sT", "smu", "mu", "T"]
Rv = nmod_mpoly_ctx.get(vs, modulus=P)
Gv = dict(zip(vs, Rv.gens()))
ni, hi = pv.index("n"), pv.index("h")
out = []
for lab, p in polys:
    dd = {}
    for m, c in p.to_dict().items():
        e = m[ni] - m[hi]
        assert e % 4 == 0 and e >= 0, (lab, e)
        for v in pv:
            if v not in ("W", "u", "T", "n", "h"):
                assert m[pv.index(v)] == 0, (lab, v)
        key = tuple((e // 4) if v == "mu" else (m[pv.index(v)] if v in pv else 0) for v in vs)
        dd[key] = (dd.get(key, 0) + int(c)) % P
    q = Rv.from_dict({k: v for k, v in dd.items() if v})
    print(lab, "terms", len(q), "degrees", dict(zip(vs, q.degrees())), flush=True)
    out.append(q)
out.append(Gv["T"] * Gv["sT"] - 1)
out.append(Gv["mu"] * Gv["smu"] - 1)
path = sys.argv[1].replace(".pkl", "_u_mu_%s.ms" % "_".join(labs))
msolve.write_input(path, out, P, vs)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "600")), mode="g2", elim=4, linalg=2,
                        cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
print("msolve %.1fs" % (time.time() - t0), run.summary()[:300])
for b in (getattr(run.answer, "basis", None) or ()):
    s = str(b)
    print("  ", s[:300], "... (len %d; has mu: %s)" % (len(s), "mu" in s))
