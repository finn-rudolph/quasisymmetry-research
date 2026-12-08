"""M166: which generators vanish identically on Fix(theta) = {d=-c, a=-dl t/2, v=-u, e=0} for symmetric constants
(omG = lFG = mFFG = mGGG = 0), mod p; and the block structure of J at a random point of the (F) family."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L
import flint
p = 65521
rnd = random.Random(5)
S, R = L.sym()
kap = {k: rnd.randrange(1, p) for k in L.CONST}
for k in ("omG", "lFG", "mFFG", "mGGG"):
    kap[k] = 0
ctx = flint.nmod_mpoly_ctx.get(("t", "c", "u"), ordering=flint.Ordering.degrevlex, modulus=p)
for name in L.NAMES:
    num = R[name][0]
    # substitute: build dict
    d = {}
    for ex, co in zip(num.monoms(), num.coeffs()):
        e = dict(zip(S.names, ex))
        val = L.res(co, p)
        for k in L.CONST:
            if e[k]:
                val = val * pow(kap[k], e[k], p) % p
        if e["e"]:
            continue
        # d = -c, a = -dl t/2, v = -u
        val = val * pow(-1, e["d"] + e["v"], p) % p
        val = val * pow((-kap["dl"] * L.inv(2, p)) % p, e["a"], p) % p
        key = (e["t"] + e["a"], e["c"] + e["d"], e["u"] + e["v"])
        d[key] = (d.get(key, 0) + val) % p
    f = ctx.from_dict({k: v for k, v in d.items() if v})
    print(name, "on Fix:", "IDENTICALLY ZERO" if f == 0 else "%d terms" % len(f))
