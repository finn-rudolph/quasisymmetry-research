import sys, time
sys.path.insert(0, "rows")
import laurent
from fractions import Fraction as Fr
L = laurent.load("rows"); ALL = laurent.ALL; R = L.chart
def lvar(name, e=1):
    ex = [0] * len(ALL); ex[ALL.index(name)] = e
    return {tuple(ex): Fr(1)}
def sc(f, s): return {k: s * v for k, v in f.items()}
def psum(*fs):
    out = {}
    for f in fs: out = laurent.add(out, f)
    return out
mul = laurent.mul
t, c, d, a, u, v, dl, omG = (lvar(n) for n in ("t", "c", "d", "a", "u", "v", "dl", "omG"))
ti = lvar("t", -1)
t0 = time.time()
DR1 = L.D(R["R1_W12"])
print("D R1 terms:", len(DR1), "time", round(time.time() - t0, 1))
X = psum(DR1, mul(laurent.add(a, sc(c, Fr(4))), R["R1_W12"]), sc(mul(mul(t, c), R["R2_W21"]), Fr(4)),
         sc(mul(lvar("t", -2), R["R3_H04"]), Fr(24)), sc(R["R5_H22"], Fr(-4)))
print("X = D R1 + (a+4c) R1 + 4 t c R2 + (24/t^2) R3 - 4 R5: terms", len(X))
L5 = [ALL.index(k) for k in ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")]
print("X contains level-5 constants:", any(ex[i] for ex in X for i in L5))
import pickle; pickle.dump(X, open("work/bianchi_X.pkl", "wb"))
ih = ALL.index("hFFF")
Xh = {tuple(e if i != ih else 0 for i, e in enumerate(ex)): co for ex, co in X.items() if ex[ih] == 1}
print("degree of X in hFFF:", max((ex[ih] for ex in X), default=0), "; coefficient of hFFF has", len(Xh), "terms")
def show(f, n=40):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:n]:
        m = "*".join(f"{ALL[i]}^{e}" if e != 1 else ALL[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}")
    return " + ".join(out)
print("coefficient of hFFF in X:", show(Xh))
# if X = nu * R0 then nu = -(coefficient of hFFF in X)   (R0 = Xi4 - hFFF)
nu = sc(Xh, Fr(-1))
Y = laurent.add(X, mul(nu, R["R0_Xi"]), -1)
print("X - nu R0: terms", len(Y))
