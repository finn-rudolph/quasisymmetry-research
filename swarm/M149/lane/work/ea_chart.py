import sys, pickle
sys.path.insert(0, "rows")
import laurent
from fractions import Fraction as Fr
L = laurent.load("rows")
ALL = laurent.ALL
def lvar(name, e=1):
    ex = [0] * len(ALL); ex[ALL.index(name)] = e
    return {tuple(ex): Fr(1)}
def lscale(f, s): return {k: s * v for k, v in f.items()}
R = L.chart
EA = laurent.add(laurent.add(R["R4_H13"], lscale(laurent.mul(lvar("t", -1), R["R3_H04"]), Fr(-4))),
                 laurent.mul(laurent.mul(lvar("t"), lvar("c")), R["R1_W12"]), -1)
used = sorted({ALL[i] for ex in EA for i, e in enumerate(ex) if e})
print("E_A on the chart: terms", len(EA), "variables:", used)
ie = ALL.index("e")
deg = {}
for ex in EA: deg[ex[ie]] = deg.get(ex[ie], 0) + 1
print("terms by power of eta:", dict(sorted(deg.items())))
# E_A' = E_A + (c u - 2 c d - dl omG/6) R0 : removes the top jet
mult = laurent.add(laurent.add(laurent.mul(lvar("c"), lvar("u")), lscale(laurent.mul(lvar("c"), lvar("d")), Fr(-2))),
                   lscale(laurent.mul(lvar("dl"), lvar("omG")), Fr(-1, 6)))
EA2 = laurent.add(EA, laurent.mul(mult, R["R0_Xi"]))
deg = {}
for ex in EA2: deg[ex[ie]] = deg.get(ex[ie], 0) + 1
print("E_A + (c u - 2 c d - dl omG/6) R0: terms", len(EA2), "by power of eta:", dict(sorted(deg.items())),
      "contains hFFF:", any(ex[ALL.index("hFFF")] for ex in EA2))
pickle.dump({"EA": EA, "EA2": EA2}, open("work/ea_chart.pkl", "wb"))
def show(f, n=60):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:n]:
        m = "*".join(f"{ALL[i]}^{e}" if e != 1 else ALL[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}")
    return " + ".join(out)
for p in sorted(deg, reverse=True)[:2]:
    part = {tuple(e if i != ie else 0 for i, e in enumerate(ex)): c for ex, c in EA2.items() if ex[ie] == p}
    print(f"coefficient of eta^{p} in E_A' ({len(part)} terms):", show(part) if len(part) <= 60 else "")
