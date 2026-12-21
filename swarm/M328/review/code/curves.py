"""M328. The order-N residual curves of elim0 in (b02, I4): T-parity, n-structure, and rewrite over Q[g, n].

usage: curves.py pickle
Writes scratch/..._g.pkl with the curves as polynomials in Q[g, n, b02, I4] (after removing T^a and n^b factors)."""
import sys, pickle
sys.path.insert(0, "swarm/M328/review/code")
from weil import fromdict, todict
from flint import fmpq_mpoly_ctx, fmpq
d = pickle.load(open(sys.argv[1], "rb"))
names = d["vars"]
R = fmpq_mpoly_ctx.get(names)
tv = names[0]
ti, ni, hi = names.index(tv), names.index("n"), names.index("h")
used = sorted({nm for _, q in d["res"] for m in q for nm, e in zip(names, m) if e and nm not in (tv, "n", "h")},
              key=names.index)
print("unknowns", used)
Rg = fmpq_mpoly_ctx.get(["g", "n"] + used)
out = []
for lab, qd in d["res"]:
    q = fromdict(R, qd)
    tpar = {m[ti] % 2 for m in qd}
    nex = sorted({m[ni] - m[hi] for m in qd})
    tmin = min(m[ti] for m in qd)
    nmin = min(m[ni] - m[hi] for m in qd)
    # weights: try n-exponent = a + w . (degrees in used)
    print(lab, "terms", len(qd), "T-parities", tpar, "T-min", tmin, "net n-exponents", nex)
    dd = {}
    for m, c in qd.items():
        assert (m[ti] - tmin) % 2 == 0
        key = ((m[ti] - tmin) // 2, m[ni] - m[hi] - nmin) + tuple(m[names.index(v)] for v in used)
        dd[key] = dd.get(key, fmpq(0)) + fmpq(*c)
    f = Rg.from_dict({k: v for k, v in dd.items() if v})
    out.append((lab, f))
    # n-dependence per monomial in used
    mon = {}
    for k in dd:
        mon.setdefault(k[2:], set()).add(k[1])
    print("   monomials (b02,I4)-> n-exponents:", {k: sorted(v) for k, v in sorted(mon.items())})
pickle.dump({"vars": list(Rg.names()), "res": [(l, todict(f)) for l, f in out]}, open(sys.argv[1].replace(".pkl", "_g.pkl"), "wb"))
for l, f in out:
    print(l, "in Q[g,n,...]: terms", len(f), "degrees", dict(zip(Rg.names(), f.degrees())))
