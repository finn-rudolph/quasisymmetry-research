"""M299 referee. Proposition G' (proof.md §6): K regular, K0 != 0, x = -1/l + x0 + x1 l + ..., x0 = n y / K0
(so Y = y/l + ...).  X87's general rows (review/x87_general.pkl), own Laurent engine (review/laurent.py)."""
import sys, pickle, time
sys.path.insert(0, "swarm/M299/review")
from flint import fmpq
from laurent import Coef, Ser

NK, NX = 9, 9
CONSTS = "b20 b11 b02 pp c30 c21 c12 c03 j2 I2 I4".split()
names = ["K0i", "ni", "K0", "y", "n"] + [f"K{j}" for j in range(1, NK)] + [f"x{j}" for j in range(1, NX)] + CONSTS
C = Coef(names, lambda g: [g["K0"] * g["K0i"] - 1, g["n"] * g["ni"] - 1])
g = C.g
n, ni, y, K0i = g["n"], g["ni"], g["y"], g["K0i"]
Kc = [g["K0"]] + [g[f"K{j}"] for j in range(1, NK)]
xc = [C.ctx.constant(-1), C.red(n * y * K0i)] + [g[f"x{j}"] for j in range(1, NX)]
K = Ser(C, 0, Kc, NK)
h = K.inv(K0i)
x = Ser(C, -1, xc, NX)
one = Ser.const(C, C.one, 10**9)
Y = (K * (x.D() - x * x - (one - h * h).scale(n * n))).scale(ni * fmpq(1, 2))
print("Y: from l^%d, [l^-1]Y =" % Y.val, Y.coeff(-1), " [l^-2]Y =", Y.coeff(-2))
xj, hj = [x], [h]
for j in range(7):
    xj.append(xj[-1].D()); hj.append(hj[-1].D())
d = pickle.load(open("swarm/M299/review/x87_general.pkl", "rb"))
cacheP = {}
def Kp(m):
    if m not in cacheP:
        cacheP[m] = K**m if m >= 0 else h ** (-m)
    return cacheP[m]
def expand(nm):
    rnames, dct = d[nm]
    total, cache = None, {}
    for mon, cf in dct.items():
        md = {v: int(e) for v, e in zip(rnames, mon) if int(e)}
        kp = md.pop("k", 0) - md.pop("L", 0)
        coef = C.ctx.constant(fmpq(int(cf.p), int(cf.q)))
        ser = Kp(kp // 2)
        for v, e in md.items():
            if v[0] in "Xh" and v[1:].isdigit():
                key = (v, e)
                if key not in cache:
                    cache[key] = (xj[int(v[1:])] if v[0] == "X" else hj[int(v[1:])]) ** e
                ser = ser * cache[key]
            elif v == "nu": coef = coef * n**e
            elif v == "ni": coef = coef * ni**e
            else: coef = coef * g[v] ** e
        term = ser.scale(C.red(coef))
        total = term if total is None else total + term
    return total
Q2, C32, Q3 = expand("Q2"), expand("C32"), expand("Q3")
print(f"Q2 from l^{Q2.val} (< l^{Q2.prec}), C32 from l^{C32.val} (< l^{C32.prec}), Q3 from l^{Q3.val} (< l^{Q3.prec})")
sh = lambda f: str(f) if len(str(f)) < 200 else f"<{len(f)} terms>"
for nm, s_, top in (("Q2", Q2, -3), ("C32", C32, -5), ("Q3", Q3, -7)):
    for j in range(s_.val, top + 1):
        print(f"[l^{j}] {nm} =", sh(s_.coeff(j)))
E = Q2.coeff(-3)
r1 = C.red(C32.coeff(-5) - fmpq(5, 4) * g["K0"] * ni * E + 9 * y * (1 + y * y))
r2 = C.red(Q3.coeff(-7) + 3 * g["K0"] * ni * ni * E - 54 * ni * y * (1 + y * y))
print("G' C32 identity holds:", r1 == 0, "| Q3 identity holds:", r2 == 0)
print("[l^-3]Q2 at y = 0 (read off above): 16 K1/(3 K0)")
