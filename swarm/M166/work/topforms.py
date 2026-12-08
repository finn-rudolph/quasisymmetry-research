"""M166: top weighted forms of the six generators (numerators) in chosen variables, constants symbolic.
Usage: swarm/sw run M166 swarm/M166/work/topforms.py "a:1,u:1,v:1,e:2" """
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brief"))
import fl
S = fl.Sys(consts=None, free=fl.CONST)
R = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
R["DR1"] = S.D(R["R1"]); R["DR2"] = S.D(R["R2"])
W = {kv.split(":")[0]: int(kv.split(":")[1]) for kv in sys.argv[1].split(",")}
w = [W.get(n, 0) for n in S.names]
for k in ("R0", "R1", "R2", "R3", "DR1", "DR2"):
    num, sh = R[k]
    best = None; terms = {}
    for ex, co in zip(num.monoms(), num.coeffs()):
        d = sum(a * b for a, b in zip(w, ex))
        terms.setdefault(d, {})[ex] = co
    top = max(terms)
    f = S.ctx.from_dict(terms[top])
    print("%s: shift %s, top w-degree %d, %d terms (of %d)" % (k, sh, top, len(f), len(num)))
    print("   ", f.factor() if len(f) < 400 else str(f)[:2000])
