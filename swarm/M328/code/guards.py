"""M328. Compare the factors of E(g) (ms5 output) with the pivot guards of elim0, mod p."""
import sys, pickle, re
from flint import nmod_poly, fmpq_mpoly_ctx, fmpq
P = int(sys.argv[1])
d = pickle.load(open(sys.argv[2], "rb"))
# pivots: solves entries (lab, var, str(c)); collect T-factors -> g polynomials
R = fmpq_mpoly_ctx.get(d["vars"]); G = dict(zip(d["vars"], R.gens()))
tv = d["vars"][0]
facs = set()
for lab, var, cs in d["solves"]:
    c = eval(re.sub(r"(\d+)/(\d+)", r"fmpq(\1,\2)", cs).replace("^", "**"), {"fmpq": fmpq}, G)
    if not hasattr(c, "factor"):
        continue
    for f, e in c.factor()[1]:
        degs = dict(zip(d["vars"], f.degrees()))
        if degs[tv] and all(v == 0 for k, v in degs.items() if k != tv):
            co = {m[0]: c for m, c in f.to_dict().items()}
            if all(k % 2 == 0 for k in co):
                facs.add(tuple(sorted((k // 2, (int(c.p), int(c.q))) for k, c in co.items())))
            else:
                facs.add(("T", tuple(sorted((k, (int(c.p), int(c.q))) for k, c in co.items()))))
print("pivot factors (in g unless marked T):")
gl = []
for f in sorted(facs, key=str):
    if f[0] == "T":
        print("   T-poly", f[1]); continue
    deg = max(k for k, _ in f)
    s = " + ".join(f"{p}/{q}*g^{k}" if q != 1 else f"{p}*g^{k}" for k, (p, q) in sorted(f, reverse=True))
    co = [0] * (deg + 1)
    for k, (p, q) in f:
        co[k] = p * pow(q, -1, P) % P
    np_ = nmod_poly(co, P)
    gl.append((s, np_))
    print("  ", s, " mod p factors:", [str(x) for x, e in np_.factor()[1]])
E = [x for x in sys.argv[3:]]
print("E factors given:", E)
