"""Exact: reduce t*R1 - D R0 (and variants) modulo R0 to a polynomial linear in eta; report sizes."""
import sys, pickle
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
def part(f, p):
    return {tuple(e if i != ie else 0 for i, e in enumerate(ex)): co for ex, co in f.items() if ex[ie] == p}
def prof(f):
    d = {}
    for ex in f: d[ex[ie]] = d.get(ex[ie], 0) + 1
    return dict(sorted(d.items()))
R0 = R["R0_Xi"]
B, C0 = part(R0, 1), part(R0, 0)
inv = sc(mul(mul(lvar("c", -1), lvar("d", -1)), lvar("t", -2)), Fr(1, 16))     # 1/(16 c d t^2)
eta = lvar("e")
def red(f):
    """reduce modulo R0: eta^2 -> (B eta + C0)/(16 c d t^2); f of degree <= 3 in eta"""
    for _ in range(4):
        top = max(prof(f), default=0)
        if top < 2: return f
        hi = part(f, top)
        f = {ex: co for ex, co in f.items() if ex[ie] != top}
        # eta^top = eta^(top-2) * (B eta + C0) * inv
        rep = mul(mul(hi, inv), laurent.add(mul(B, lvar("e", top - 1)), mul(C0, lvar("e", top - 2))))
        f = laurent.add(f, rep)
    return f
DR0 = pickle.load(open("work/DR0.pkl", "rb"))
t = lvar("t")
cands = {
    "R1": R["R1_W12"], "DR0": DR0, "R5": R["R5_H22"],
    "t R1 - D R0": laurent.add(mul(t, R["R1_W12"]), DR0, -1),
}
out = {}
for nm, f in cands.items():
    g = red(f)
    out[nm] = g
    print(f"{nm}: raw terms {len(f)} {prof(f)} -> reduced mod R0: terms {len(g)} {prof(g)}; eta^1 part {len(part(g,1))} terms")
pickle.dump(out, open("work/reduced.pkl", "wb"))
