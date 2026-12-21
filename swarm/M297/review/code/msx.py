"""M297. Exceptional g of the two-end system: msolve elimination to T over F_p.

usage: msx.py N rows pairs sign [prime]
pairs '0' (21) or '1' (first pair, lam,O per end).  sign '+': conj end T'=T; '-': T'=-T.  j = sqrt(-1) mod p."""
import sys, time, os
sys.path.insert(0, "swarm/M297/review/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx
from qslib import msolve

N = int(sys.argv[1]); ROWS = sys.argv[2]; pk = sys.argv[3]; sign = sys.argv[4]
P = int(sys.argv[5]) if len(sys.argv) > 5 else 65537
JV = next(x for x in range(2, P) if pow(x, 2, P) == P - 1) if P != 65537 else 256
extra = {"0": [], "1": ["lam", "O"]}[pk]
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"] + extra
vars_ = ["j", "T", "n", "h"] + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
pairs = {}
if pk == "1":
    j, n, lam, O = G["j"], G["n"], G["lam"], G["O"]
    z = R.constant(0)
    pairs = {"a": (1, [j * n * lam, z, j * n * O]), "b": (1, [-n * lam, z, n * O])}
S, eqs = expand(R, G, N, pairs=pairs, verbose=False, rows=ROWS)
eql = [c for ser in eqs.values() for c in ser if c]
names = list(R.names())
allv = PROF + unk + [u + "c" for u in unk] + (["slam", "slamc"] if pk == "1" else []) + ["sT", "T"]
idx = {v: i for i, v in enumerate(allv)}
gens = []
for copy in (0, 1):
    jv = JV if copy == 0 else P - JV
    for p in eql:
        terms = {}
        for mono, c in p.to_dict().items():
            e = dict(zip(names, map(int, mono)))
            coef = int(c.p) * pow(int(c.q), -1, P) % P * pow(jv, e["j"], P) % P
            if copy == 1 and sign == "-":
                coef = coef * pow(P - 1, e["T"], P) % P
            key = [0] * len(allv)
            for nm, d in e.items():
                if d and nm not in ("j", "n", "h"):
                    key[idx[nm + ("c" if copy and nm in unk else "")]] += d
            key = tuple(key)
            terms[key] = (terms.get(key, 0) + coef) % P
        terms = {k: v for k, v in terms.items() if v}
        if terms:
            gens.append(terms)
def mono(**kw):
    return tuple(kw.get(v, 0) for v in allv)
z0 = mono()
gens.append({mono(T=1, sT=1): 1, z0: P - 1})
if pk == "1":
    gens.append({mono(lam=1, slam=1): 1, z0: P - 1})
    gens.append({mono(lamc=1, slamc=1): 1, z0: P - 1})
path = f"scratch/M297R_msx_N{N}_{ROWS}_{pk}_{sign}_{P}.ms"
w = msolve.write_input(path, gens, P, allv)
print("written", path, len(gens), "equations", len(allv), "variables", flush=True)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "500")), mode="g2", elim=len(allv) - 1,
                        linalg=2, cores="12-13", max_rss_gb=2.5,
                        executable="/usr/bin/msolve", require_pass=False)
print(f"msolve {time.time()-t0:.1f}s", run.summary()[:300])
print("answer:", str(run.answer)[:3000])
