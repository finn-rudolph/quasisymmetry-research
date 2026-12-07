import sys
sys.path.insert(0, "rows")
import qform
Q = qform.load("rows")
V, IDX = qform.VARS, qform.IDX
i0, ib0 = IDX["q0"], IDX["qb0"]
def show(f, n=80):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:n]:
        m = "*".join(f"{V[i]}^{e}" if e != 1 else V[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}" if m else f"{co}")
    return " + ".join(out) + (" ..." if len(f) > n else "")
for nm in ("C3", "W11", "R0_Xi", "R1_W12", "R5_H22"):
    f0 = {ex: c for ex, c in Q[nm].items() if ex[i0] == 0 and ex[ib0] == 0}
    jets = sorted({V[i] for ex in f0 for i, e in enumerate(ex) if e and V[i].startswith("q")})
    print(nm, "at q0=qb0=0:", len(f0), "terms; jets", jets)
    if len(f0) <= 80: print("   ", show(f0))
    # also all jets zero
    jz = [IDX[f"q{j}"] for j in range(qform.NJ)] + [IDX[f"qb{j}"] for j in range(qform.NJ)]
    f00 = {ex: c for ex, c in Q[nm].items() if all(ex[i] == 0 for i in jz)}
    print("   all jets zero:", len(f00), "terms:", show(f00, 60))
