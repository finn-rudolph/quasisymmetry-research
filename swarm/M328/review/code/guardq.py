"""M328. Exact closure of a guard g0 = -tau0^2 with tau0 rational (sign -): the full Weil system of 21 (all parts,
order N, n symbolic) over Q at tau = tau0; unit-pivot linear elimination over Q, then Singular std over Q (expect 1).
usage: guardq.py N tau0(a/b)"""
import sys, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from weil import load
from flint import fmpq_mpoly_ctx, fmpq
from qslib import singular
N = int(sys.argv[1]); a, b = map(int, sys.argv[2].split("/"))
R, E = load(f"scratch/M328R_weil_N{N}_QCMN_-.pkl")
names = list(R.names()); pv = names[1:]
Rq = fmpq_mpoly_ctx.get(pv); Gq = dict(zip(pv, Rq.gens()))
nh = Gq["n"] * Gq["h"] - 1
t = fmpq(a, b)
eqs = []
for l in [l for m in range(N + 1) for s in "RQCMN" for p in "ri" for l in [f"{s}{m}{p}"] if l in E]:
    dd = {}
    for m, c in E[l].to_dict().items():
        dd[tuple(m[1:])] = dd.get(tuple(m[1:]), fmpq(0)) + c * t ** m[0]
    f = Rq.from_dict({k: v for k, v in dd.items() if v}) % nh
    if f:
        eqs.append((l, f))
bidx = [pv.index("n"), pv.index("h")]
def unit(c):
    return len(c) == 1 and all(dd == 0 for i, dd in enumerate(c.degrees()) if i not in bidx)
def inv(c):
    (mono, co), = c.to_dict().items()
    return Rq.constant(1 / co) * Gq["h"] ** mono[bidx[0]] * Gq["n"] ** mono[bidx[1]]
order = sorted([v for v in pv if v not in ("n", "h")], key=lambda v: (0 if v[0] in "XUV" else 1, -int(v[1]) if v[0] in "XUV" else 0))
pending, residual = list(eqs), []
t0 = time.time()
while pending:
    lab, f = pending.pop(0)
    if not f:
        continue
    for v in (order if lab[0] in "RQC" else order[::-1]):
        i = pv.index(v)
        if f.degrees()[i] != 1:
            continue
        c = f.derivative(v)
        if not unit(c):
            continue
        val = (-(f - c * Gq[v]) * inv(c)) % nh
        sub = [val if w == v else Gq[w] for w in pv]
        pending = [(l2, q.compose(*sub) % nh) for l2, q in pending]
        residual = [(l2, q.compose(*sub) % nh) for l2, q in residual]
        break
    else:
        residual.append((lab, f))
residual = [(l, q) for l, q in residual if q]
used = sorted({v for _, q in residual for v, dd in zip(pv, q.degrees()) if dd} | {"n", "h"}, key=pv.index)
print(f"elimination {time.time()-t0:.1f}s; residual {len(residual)} eqs in {used}: {[l for l, _ in residual]}", flush=True)
def text(q):
    out = []
    for m, c in q.to_dict().items():
        mono = "*".join(f"{v}^{e}" for v, e in zip(pv, m) if e)
        out.append(f"({c})" + ("*" + mono if mono else ""))
    return "+".join(out)
script = "ring r = 0,(" + ",".join(used) + "),dp;\nideal I = " + ",\n".join(text(q) for _, q in residual) + ",n*h-1;\n"
script += "ideal G = std(I);\n" + singular.emit("G", "G") + "\n"
run = singular.run(script, timeout=240, max_rss_gb=2.5, cores="12-13")
print("Singular ok", run.ok, run.summary()[:200] if not run.ok else "", "G =", str(run.values.get("G", ""))[:200])
