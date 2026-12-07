import sys
sys.path.insert(0, "rows")
import qform
from fractions import Fraction as Fr
Q = qform.load("rows")
V, IDX = qform.VARS, qform.IDX
add, mul, var, scale = qform.add, qform.mul, qform.var, qform.scale
t, q0, qb0 = var("t"), var("q0"), var("qb0")
EA = add(add(Q["R4_H13"], scale(mul(var("t", -1), Q["R3_H04"]), Fr(-4))), mul(mul(t, q0), Q["R1_W12"]), -1)
def info(f, name):
    used = sorted({V[i] for ex in f for i, e in enumerate(ex) if e})
    jets = [v for v in used if v.startswith("q")]
    print(name, "terms:", len(f), "| constants:", [v for v in used if v in qform.CONST], "| jets:", jets)
info(EA, "E_A = R4 - (4/t) R3 - t q0 R1")
# the iota-image: R6, R7, R2 (iota R1 = -t R2, iota R3 = t^4 R7, iota R4 = t^2 R6 on the chart)
EB = add(add(Q["R6_H31"], scale(mul(var("t"), Q["R7_H40"]), Fr(-4))), mul(mul(var("t", -1), qb0), Q["R2_W21"]), +1)
info(EB, "E_B = R6 - 4 t R7 + (qb0/t) R2")
for s in (-1,):
    EB2 = add(add(Q["R6_H31"], scale(mul(var("t"), Q["R7_H40"]), Fr(-4))), mul(mul(var("t", -1), qb0), Q["R2_W21"]), s)
    info(EB2, f"E_B' (sign {s})")
def show(f, n=30):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:n]:
        m = "*".join(f"{V[i]}^{e}" if e != 1 else V[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}")
    return " + ".join(out)
def coeff(f, name):
    i = IDX[name]; co = {}
    for ex, c in f.items():
        if ex[i] == 1:
            k = list(ex); k[i] = 0; co[tuple(k)] = c
    return co
for nm in ("q5", "qb5", "q4", "qb4"):
    c = coeff(EA, nm)
    print("E_A coeff of", nm, ":", show(c) if len(c) < 30 else f"{len(c)} terms")
