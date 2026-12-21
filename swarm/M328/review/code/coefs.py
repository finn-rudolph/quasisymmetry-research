"""M328. Factored coefficients of the residual curves in (b, J), b = b02, J = n*I4, over Q[g, mu], mu = n^4.

usage: coefs.py elim0_pickle labels"""
import sys, pickle
sys.path.insert(0, "swarm/M328/review/code")
from weil import fromdict, todict
from flint import fmpq_mpoly_ctx, fmpq
d = pickle.load(open(sys.argv[1], "rb"))
names = d["vars"]; tv = names[0]
ti, ni, hi, bi, Ii = [names.index(v) for v in (tv, "n", "h", "b02", "I4")]
Rg = fmpq_mpoly_ctx.get(["g", "mu", "b", "J"])
out = {}
for lab, qd in d["res"]:
    if lab not in sys.argv[2].split(","):
        continue
    tmin = min(m[ti] for m in qd)
    dd = {}
    for m, c in qd.items():
        e = m[ni] - m[hi] - m[Ii]
        assert e % 4 == 0 and (m[ti] - tmin) % 2 == 0, (lab, m)
        key = ((m[ti] - tmin) // 2, e // 4, m[bi], m[Ii])
        dd[key] = dd.get(key, fmpq(0)) + fmpq(*c)
    f = Rg.from_dict({k: v for k, v in dd.items() if v})
    emin = min(k[1] for k in f.to_dict())
    assert emin >= 0
    out[lab] = f
    print(f"== {lab}: {len(f)} terms, degrees g,mu,b,J = {f.degrees()}, T^{tmin}")
    co = {}
    for m, c in f.to_dict().items():
        co.setdefault((m[3], m[2], m[1]), {})[(m[0], 0, 0, 0)] = c
    for k in sorted(co):
        p = Rg.from_dict(co[k])
        fl = p.factor()
        s = " * ".join(f"({x})^{e}" if e > 1 else f"({x})" for x, e in fl[1])
        print(f"   J^{k[0]} b^{k[1]} mu^{k[2]}: {fl[0]} {s[:400]}")
pickle.dump({"vars": list(Rg.names()), "res": [(l, todict(f)) for l, f in out.items()]},
            open(sys.argv[1].replace(".pkl", "_bJ.pkl"), "wb"))
