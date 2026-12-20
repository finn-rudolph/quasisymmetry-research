"""M277. The real vacuum conic, checked directly in 50-digit real arithmetic on X162's rows.

Run: swarm/sw run M277 swarm/M277/vacuum_real.py > swarm/M277/vacuum_real.txt
Jets of p = (1 - n/om) D log k and Y = (om - n)(A - 1/K) by symbolic differentiation; constants: pp = I2 = I4 = 0,
b11 = c21 = c03 = 0 and X31's rational functions for b20, b02, c30, c12, j2.  Prints Q2, C32, Q3 at several l,
next to the size of their largest term, and the Riccati defect.  Numerical (50 digits).
"""
import json
import sys
import sympy as sp

sys.path.insert(0, "swarm/X162")
import cartesian as C

DPS = 60
A0 = sp.Float("3.7481243052488845431594708108093524855216698768213", DPS)
s0 = sp.Float("1.0850227682025682316313461367627901927099744213521", DPS)
N0 = sp.Float("1.0497682502201351982314051355478588395388693304764", DPS)
# refine the three numbers by Newton on (h, g) and the formula for N, so that they carry DPS digits
A, s, l = sp.symbols("A s l")
h = sp.sympify("44*A**4*s**5 - 304*A**4*s**4 + 812*A**4*s**3 - 1056*A**4*s**2 + 672*A**4*s - 168*A**4 - 64*A**2*s**5 + 388*A**2*s**4 - 897*A**2*s**3 + 980*A**2*s**2 - 497*A**2*s + 90*A**2 + 84*s**5 - 564*s**4 + 1513*s**3 - 2032*s**2 + 1370*s - 372")
g = sp.sympify("4*A**4*s**5 + 40*A**4*s**4 - 236*A**4*s**3 + 432*A**4*s**2 - 336*A**4*s + 96*A**4 + 96*A**2*s**5 - 548*A**2*s**4 + 1203*A**2*s**3 - 1255*A**2*s**2 + 609*A**2*s - 105*A**2 + 28*s**5 - 68*s**4 - 103*s**3 + 477*s**2 - 522*s + 189")
sol = sp.nsolve([h, g], [A, s], [A0, s0], prec=DPS)
A0, s0 = sol[0], sol[1]
N0 = A0 * (4*s0 - 5) / (2 * (A0**4 - 1) * (s0 - 1)**2 * (2*s0 - 3))
n0 = sp.sqrt(N0)
om0 = s0 * n0
J0 = (om0 - n0) * A0
print("A =", sp.N(A0, 50)); print("n =", sp.N(n0, 50)); print("om =", sp.N(om0, 50)); print("J =", sp.N(J0, 50))
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
As, Js, nus, oms = sp.symbols("A J nu om")
vals = {As: A0, Js: J0, nus: n0, oms: om0}
const = {k: sp.N(sp.sympify(v).subs(vals), DPS) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
print("X31 closed forms: pp =", sp.N(const["pp"], 5), " I4 =", sp.N(const["I4"], 5), " I2 =", sp.N(J0 + (n0 - om0) * A0, 5))
const.update(pp=0, I4=0, I2=0, b11=0, c21=0, c03=0)

e0 = sp.sqrt(A0**2 - 1)
K = A0 + e0 * sp.cos(2 * om0 * l)
sig = sp.diff(K, l) / (2 * om0 * K)
x = -n0 * sig
p = sp.diff(K, l) / (2 * K) + x
Y = (J0 - om0 / K) - 0 + n0 / K          # tau - I2 + n/K with I2 = 0
ric = sp.diff(x, l) - (x**2 + n0**2 * (1 - 1 / K**2) + 2 * n0 * Y / K)
rows = C.raw(top=4, plateau=False)
JM = 9
Pj = [p]; Tj = [Y]
for j in range(JM):
    Pj.append(sp.diff(Pj[-1], l)); Tj.append(sp.diff(Tj[-1], l))
names = C.names
worst = 0
for lv in ("0.3", "1.1", "2.0", "2.7"):
    lv = sp.Float(lv, DPS)
    kv = sp.sqrt(sp.N(K.subs(l, lv), DPS))
    v = {"k": kv, "ki": 1 / kv, "nu": n0, "ni": 1 / n0, "x": sp.N(x.subs(l, lv), DPS)}
    for j in range(JM + 1):
        v[f"P{j}"] = sp.N(Pj[j].subs(l, lv), DPS)
        v[f"T{j}"] = sp.N(Tj[j].subs(l, lv), DPS)
    v.update(const)
    out = []
    for name in ("Q2", "C32", "Q3"):
        tot, big = sp.Float(0, DPS), sp.Float(0, DPS)
        for mon, c in rows[name].to_dict().items():
            term = sp.Rational(int(c.p), int(c.q))
            for nm, ex in zip(names, mon):
                ex = int(ex)
                if ex:
                    term = term * v.get(nm, 0) ** ex
            tot += term
            big = max(big, abs(term))
        out.append((name, tot, big))
        worst = max(worst, abs(tot) / big)
    print(f"l = {lv}: K = {sp.N(kv**2, 8)}, Riccati defect {sp.N(ric.subs(l, lv), 5)}; " +
          "; ".join(f"{nm} = {sp.N(t, 5)} (largest term {sp.N(b, 5)})" for nm, t, b in out))
print("largest |row| / |largest term| =", sp.N(worst, 5))
print("PASS" if worst < sp.Float(10) ** (-40) else "FAIL")
