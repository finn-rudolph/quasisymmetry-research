import sys, time, pickle
sys.path.insert(0, "rows")
import laurent
from fractions import Fraction as Fr
L = laurent.load("rows"); ALL = laurent.ALL; R = L.chart
ie = ALL.index("e")
def lvar(name, e=1):
    ex = [0] * len(ALL); ex[ALL.index(name)] = e
    return {tuple(ex): Fr(1)}
def sc(f, s): return {k: s * v for k, v in f.items()}
def psum(*fs):
    out = {}
    for f in fs: out = laurent.add(out, f)
    return out
mul = laurent.mul
def prof(f):
    d = {}
    for ex in f: d[ex[ie]] = d.get(ex[ie], 0) + 1
    return dict(sorted(d.items()))
def part(f, p):
    return {tuple(e if i != ie else 0 for i, e in enumerate(ex)): co for ex, co in f.items() if ex[ie] == p}
def show(f, n=40):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:n]:
        m = "*".join(f"{ALL[i]}^{e}" if e != 1 else ALL[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}" if m else f"{co}")
    return " + ".join(out) + (" ..." if len(f) > n else "")
DR0 = L.D(R["R0_Xi"])
for nm, f in (("R0", R["R0_Xi"]), ("R1", R["R1_W12"]), ("R2", R["R2_W21"]), ("R5", R["R5_H22"]), ("DR0", DR0)):
    print(nm, "terms", len(f), "by eta-power", prof(f))
for nm, f in (("R1", R["R1_W12"]), ("DR0", DR0), ("R5", R["R5_H22"])):
    top = max(prof(f))
    print(f"top eta-coefficient of {nm} (eta^{top}):", show(part(f, top)))
    print(f"   next (eta^{top-1}):", show(part(f, top - 1), 12))
pickle.dump(DR0, open("work/DR0.pkl", "wb"))
