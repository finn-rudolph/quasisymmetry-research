"""M166: top forms of the six generators in (a,u,v,e) with weights (1,1,1,2), constants symbolic.
Checks that they have the form s^k F_i(a,u,v,e; G) with s = t c d, G = (omF - 4)/s, and writes F_i (in a,u,v,e,G) to a
Singular file work/topforms_G.sing.  Usage: swarm/sw run M166 swarm/M166/work/topforms_sing.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "brief"))
import fl
from flint import fmpq_mpoly_ctx, Ordering, fmpq
S = fl.Sys(consts=None, free=fl.CONST)
R = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
R["DR1"] = S.D(R["R1"]); R["DR2"] = S.D(R["R2"])
W = {"a": 1, "u": 1, "v": 1, "e": 2}
w = [W.get(n, 0) for n in S.names]
ctx = fmpq_mpoly_ctx.get(("a", "u", "v", "e", "G"), Ordering.degrevlex)
idx = {n: S.names.index(n) for n in S.names}
out = []
for k in ("R0", "R1", "R2", "R3", "DR1", "DR2"):
    num, sh = R[k]
    terms = {}
    for ex, co in zip(num.monoms(), num.coeffs()):
        d = sum(a * b for a, b in zip(w, ex))
        terms.setdefault(d, []).append((ex, co))
    top = max(terms)
    # rewrite omF = 4 + g: expand
    g_ctx = fmpq_mpoly_ctx.get(S.names + ("g",), Ordering.degrevlex)
    gg = g_ctx.gens()
    f = g_ctx.from_dict({})
    for ex, co in terms[top]:
        m = g_ctx.from_dict({tuple(ex) + (0,): co})
        f += m
    iom = S.names.index("omF")
    # substitute omF -> 4 + g
    vals = list(gg)
    vals[iom] = 4 + gg[-1]
    f = f.compose(*vals) if hasattr(f, "compose") else None
    # check form: each monomial t^i c^i d^i g^j with i + j constant, no other constants
    res = {}
    kk = set()
    for ex, co in zip(f.monoms(), f.coeffs()):
        e = dict(zip(S.names + ("g",), ex))
        i = e["t"]
        assert e["c"] == i and e["d"] == i, (k, e)
        assert all(e[n] == 0 for n in fl.CONST), (k, e)
        kk.add(i + e["g"])
        key = (e["a"], e["u"], e["v"], e["e"], e["g"])
        res[key] = res.get(key, 0) + co
    assert len(kk) == 1, (k, kk)
    F = ctx.from_dict(res)
    print(k, "top degree", top, "form s^%d F(G); F has %d terms" % (kk.pop(), len(F)))
    out.append((k, F))
with open(os.path.join(HERE, "topforms_G.sing"), "w") as fh:
    fh.write("// M166 topforms_sing.py: top (a:1,u:1,v:1,e:2)-forms of R0,R1,R2,R3,DR1,DR2 numerators; s=tcd=1, G=(omF-4)/s\n")
    for k, F in out:
        fh.write("poly T%s = %s;\n" % (k, str(F).replace("^", "^")))
print("written")
