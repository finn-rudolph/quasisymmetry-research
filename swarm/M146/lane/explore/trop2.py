# Tropical survey, step 2: group surviving weight vectors by initial-form signature and write a Singular test
# (generic numeric constants mod p; a map, not a proof).
import sys, itertools, random
sys.path.insert(0, "../rows")
import numpy as np
import laurent
from laurent import ALL, CHART, CONST
from fractions import Fraction
L = laurent.load("../rows")
random.seed(7)
p = 32003
vals = {k: Fraction(random.randint(2, 97), random.randint(2, 89)) for k in CONST}
def spec(f):
    g = laurent.specialize(f, vals)
    exs = np.array([ex[:7] for ex in g], dtype=np.int16)
    cos = [int(co.numerator) * pow(int(co.denominator), -1, p) % p for co in g.values()]
    return exs, cos
FE = {k: spec(L.field[k]) for k in CHART}
RE = [spec(L.chart[n]) for n in laurent.ROWS]
tag = sys.argv[1]
sigs = {}
for line in open(f"trop1_{tag}.out"):
    v = [int(x) for x in line.split()]
    pi, W = v[0], np.array(v[1:], dtype=np.int32)
    sig = []
    for j, x in enumerate(CHART):
        E, _ = FE[x]
        O = E.astype(np.int32) @ W
        M = O.max(); am = tuple(np.nonzero(O == M)[0])
        th = W[j]
        if th != 0:
            mode = "bal" if M == th + pi else "van"
        else:
            mode = "free" if M <= pi - 1 else "van"
        sig.append((mode, am if mode != "free" else (), int(th) if mode == "bal" else 0))
    for E, _ in RE:
        O = E.astype(np.int32) @ W
        M = O.max(); sig.append(tuple(np.nonzero(O == M)[0]))
    sig = tuple(sig)
    sigs.setdefault(sig, []).append(v)
print("distinct signatures:", len(sigs))
names = ["t", "c", "d", "a", "u", "v", "e"]
def poly(E, cos, idxs):
    sub = E[list(idxs)]
    mn = sub.min(axis=0)
    terms = []
    for i, ex in zip(idxs, sub - mn):
        mon = "*".join(f"{n}^{int(k)}" for n, k in zip(names, ex) if k)
        terms.append(f"{cos[i]}" + ("*" + mon if mon else ""))
    return "+".join(terms), mn
with open(f"trop2_{tag}.sing", "w") as fh:
    fh.write("ring r = 32003,(t,c,d,a,u,v,e,ph,w),dp;\noption(noredefine);\nideal I; ideal G;\n")
    reps = []
    for n, (sig, lst) in enumerate(sigs.items()):
        gens = []
        for j, x in enumerate(CHART):
            mode, am, th = sig[j]
            if mode == "free": continue
            E, cos = FE[x]
            s, mn = poly(E, cos, am)
            if mode == "van": gens.append(s)
            else:
                # in(F_x) = -th*ph*x0 ;  in(F_x) = mon(mn) * s
                lhs = "*".join(f"{nm}^{int(k)}" for nm, k in zip(names, np.maximum(mn, 0)) if k) or "1"
                rhs = "*".join(f"{nm}^{int(-k)}" for nm, k in zip(names, np.minimum(mn, 0)) if k) or "1"
                gens.append(f"({lhs})*({s})+({th})*ph*{x}*({rhs})")
        for (E, cos), am in zip(RE, sig[7:]):
            gens.append(poly(E, cos, am)[0])
        fh.write("I = " + ",\n".join(gens) + ", w*t*c*d*a*u*v*e*ph-1;\n")
        fh.write(f"G = std(I); \"SIG {n} \" + string(dim(G));\n")
        reps.append((n, len(lst), lst[0], sorted(set(v[0] for v in lst))))
    fh.write("quit;\n")
with open(f"trop2_{tag}.reps", "w") as fh:
    for r in reps: fh.write(repr(r) + "\n")
