import sys
sys.path.insert(0, "rows")
import qform
Q = qform.load("rows")
V = qform.VARS; IDX = qform.IDX
def show(f):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True):
        m = "*".join(f"{V[i]}^{e}" if e != 1 else V[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}" if m else f"{co}")
    return " + ".join(out)
def coeff(f, name):
    i = IDX[name]; co = {}
    for ex, c in f.items():
        if ex[i]:
            assert ex[i] == 1, (name, ex[i])
            k = list(ex); k[i] = 0; co[tuple(k)] = c
    return co
for name, j in (("C3", 2), ("W11", 3), ("R0_Xi", 4), ("R1_W12", 5), ("R2_W21", 5), ("R5_H22", 5), ("R3_H04", 6), ("R4_H13", 6), ("R6_H31", 6), ("R7_H40", 6)):
    for side in ("q", "qb"):
        co = coeff(Q[name], f"{side}{j}")
        print(name, f"coeff of {side}{j}:", show(co) if len(co) < 40 else f"{len(co)} terms")
    if name in ("R1_W12", "R5_H22", "R3_H04", "R4_H13", "R0_Xi"):
        for side in ("q", "qb"):
            co = coeff(Q[name], f"{side}{j-1}") if all(ex[IDX[f'{side}{j-1}']] <= 1 for ex in Q[name]) else None
            if co is not None:
                print("   ", name, f"coeff of {side}{j-1}:", show(co) if len(co) < 25 else f"{len(co)} terms")
