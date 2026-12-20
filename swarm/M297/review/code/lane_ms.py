"""M297 referee. The lane's own chart (local.expand) for the two-end system with pairs, sent whole to msolve over F_p.

usage: lane_ms.py N rows T(a/b | ja/b) sign mode     mode: first | nofirst | all ; sign + or -
No guarded elimination: tests the lane's two25.py + resid/resms2 pipeline against a direct Groebner basis."""
import sys, os, time
sys.path.insert(0, "swarm/M297/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx
from qslib import msolve

N = int(sys.argv[1]); ROWS = sys.argv[2]; tv = sys.argv[3]; sign = sys.argv[4]; MODE = sys.argv[5]
P, JV = 65537, 256
AMPS = ([] if MODE == "nofirst" else ["lam", "O"]) + (["be", "ga", "al", "alo", "F3", "F3o"] if MODE != "first" else [])
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"] + AMPS
vars_ = ["j", "T", "n", "h"] + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
j, n = G["j"], G["n"]
z = R.constant(0)
pairs = {}
if MODE != "nofirst":
    pairs.update({"a": (1, [j * n * G["lam"], z, j * n * G["O"]]), "b": (1, [-n * G["lam"], z, n * G["O"]])})
if MODE != "first":
    be, ga, al, alo, F3, F3o = [G[v] for v in ["be", "ga", "al", "alo", "F3", "F3o"]]
    pairs.update({"c": (2, [j * be, z, z, z, j * ga]), "d": (2, [-be, z, z, z, ga]),
                  "a3": (1, [j * al, z, j * alo]), "b3": (1, [-al, z, alo]),
                  "c3": (3, [j * F3, z, z, z, z, z, j * F3o]), "d3": (3, [-F3, z, z, z, z, z, F3o])})
t0 = time.time()
S, eqs = expand(R, G, N, rows=ROWS, pairs=pairs, verbose=False)
print("expanded %.1fs" % (time.time() - t0), flush=True)
imag = tv.startswith("j")
a, b = map(int, tv.lstrip("j").split("/"))
Tv = a * pow(b, -1, P) % P
if imag:
    Tv = Tv * JV % P
pv = PROF + unk + [u + "c" for u in unk]
Rp = nmod_mpoly_ctx.get(pv, modulus=P)
names = list(R.names())
out = []
for copy in (0, 1):
    jv = JV if copy == 0 else P - JV
    tt = Tv if (copy == 0 or sign == "+") else (P - Tv) % P
    for ser in eqs.values():
        for c in ser:
            if not c:
                continue
            d = {}
            for mono, co in c.to_dict().items():
                e = dict(zip(names, map(int, mono)))
                cf = int(co.p) * pow(int(co.q), -1, P) % P
                cf = cf * pow(jv, e["j"], P) * pow(tt, e["T"], P) % P   # n = h = 1
                key = tuple(e.get(v[:-1] if (copy == 1 and v.endswith("c") and v[:-1] in unk) else v, 0)
                            if (copy == 1 and v.endswith("c") and v[:-1] in unk) or (v in PROF) or (copy == 0 and v in unk)
                            else 0 for v in pv)
                d[key] = (d.get(key, 0) + cf) % P
            f = Rp.from_dict({k: v for k, v in d.items() if v})
            if f != 0:
                out.append(f)
path = f"scratch/M297R_lane_ms_N{N}_{ROWS}_{tv.replace('/', '_')}_{sign}_{MODE}.ms"
msolve.write_input(path, out, P, pv)
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "800")), mode="g2", linalg=2, cores="12-13",
                        max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
print(f"[lane_ms N={N} rows={ROWS} T={tv} sign={sign} mode={MODE}] %.1fs" % (time.time() - t0), run.summary()[:120])
