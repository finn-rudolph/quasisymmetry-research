"""Late X78 referee: own recomputation of proj6_surfaces.md, "All the moving isolated directions ...".

Setting (the lane's): C != 0; d and R = q - C/t nonconstant, algebraically dependent; rho = E_d R (E_d = d d/dd);
W = D log d algebraic over C(t, d); D = y E_t + W E_d + (Dy) d/dy; q = R + C/t, c = q/d; omega_F = 4 + 24 C
(isolated direction (u/a, v/a) = (4G/3, 0) with d(q - C/t) = 0, i.e. o - 4 = 24 C). x = t^(1/4).
Exact computation with the full derivation in the Bishop section (own_core docstring).

Mode "c3": W generic (symbols Wg, Wt = E_t W, Wd = E_d W): the y-coefficients of C3.
Mode "w11": W = Wm8 t^-2 + Wm4 t^-1 + W0 + W1 t^(1/4), coefficients algebraic over C(d) (symbols with E_d-jets
Wm8_k, ...): the y-coefficients of W11/i and H03 and their x^4, x^12 parts.
"""
import sys
import time

import sympy as sp
from own_core import PARAMS, PR, laurent_terms, raw_rows, evaluate_row

NJ = 6
mode = sys.argv[1] if len(sys.argv) > 1 else "w11"
t0 = time.time()
WN = ("Wm8", "Wm4", "W0", "W1")
names = ["x", "d", "R", "y", "delta", "C"] + [f"rho{k}" for k in range(NJ + 2)] \
    + [f"{w}_{k}" for w in WN for k in range(NJ + 2)] + ["Wg", "Wt", "Wd"] + PARAMS
Rg = PR(names, inverses=("x", "d"))
x, d, Rr, y, delta, C = (Rg[k] for k in ("x", "d", "R", "y", "delta", "C"))
xi, di = Rg.inv_of("x"), Rg.inv_of("d")
h = Rg["hF"]
t, ti = x**4, xi**4
q = Rr + C*ti
c = Rg.reduce(q*di)
if mode == "c3":
    W = Rg["Wg"]
    Rg.field["Wg"] = y*Rg["Wt"] + W*Rg["Wd"]
else:
    W = Rg[f"Wm8_0"]*xi**8 + Rg["Wm4_0"]*xi**4 + Rg["W0_0"] + Rg["W1_0"]*x
    for w in WN:
        for k in range(NJ + 1):
            Rg.field[f"{w}_{k}"] = W*Rg[f"{w}_{k+1}"]
Rg.set_log("x", y*Rg.c("1/4"))
Rg.set_log("d", W)
Rg.field["R"] = W*Rg["rho0"]
for k in range(NJ + 1):
    Rg.field[f"rho{k}"] = W*Rg[f"rho{k+1}"]
a = c + d - delta*t*Rg.c("1/2") - y*Rg.c("1/2")
b = a + delta*t
Da = h - a**2 - 2*delta*t*c
Dc, Dd = Rg.D(c), Rg.D(d)
Rg.field["y"] = Rg.reduce(2*(Dc + Dd) - 2*Da - delta*t*y)
assert Rg.reduce(Rg.D(t) - t*y) == 0
env = {"K0": Rg.one, "Kb0": ti, "u0": Rg.one, "ub0": t, "g0": Rg.reduce(a), "gb0": Rg.reduce(b*ti)}
for p in PARAMS:
    env[p] = Rg[p]
env["omF"] = 4 + 24*C
DlogK = a - 2*c
P, Pb = Rg.reduce(t*c), Rg.reduce(d*ti)
for j in range(5):
    env[f"Q{j}"], env[f"Qb{j}"] = P, Pb
    P, Pb = Rg.reduce(Rg.D(P) + 2*DlogK*P), Rg.reduce(Rg.D(Pb) - 2*DlogK*Pb)
print("jets done", round(time.time() - t0, 1), "s; terms of Q4, Qb4:", len(env["Q4"]), len(env["Qb4"]), flush=True)
rows = raw_rows()
iy, ix = Rg.names.index("y"), Rg.names.index("x")


def ycoeffs(f):
    out = {}
    for e, co in laurent_terms(Rg, f).items():
        out.setdefault(e[iy], {})[e] = co
    return out


def show(dct):
    expr = 0
    for e, co in dct.items():
        term = sp.Rational(int(co.p), int(co.q))
        for nm, k in zip(Rg.names, e):
            if k:
                term *= sp.Symbol(nm)**k
        expr += term
    return expr


if mode == "c3":
    yc = ycoeffs(evaluate_row(Rg, rows["C3"], env))
    print("C3 y-degrees:", sorted(yc), flush=True)
    y1 = sp.expand(show(yc[1]).subs(sp.Symbol("y"), 1))
    Wg, Wt, rho = sp.symbols("Wg Wt rho0")
    lin = sp.Poly(y1, Wg, Wt)
    print("C3 [y^1]: coefficient of Wt =", sp.factor(lin.coeff_monomial(Wt)), "; of Wg =",
          sp.factor(lin.coeff_monomial(Wg)), flush=True)
    rest = sp.expand(y1 - lin.coeff_monomial(Wt)*Wt - lin.coeff_monomial(Wg)*Wg)
    unit = sp.factor(lin.coeff_monomial(Wt)/(8*rho))
    Bd = sp.expand(sp.cancel(rest/unit))
    xx = sp.Symbol("x")
    print("  unit =", unit, "; B_d x-powers:", sorted(set(sp.Poly(sp.expand(Bd*xx**16), xx).monoms())), flush=True)
    print("  B_d =", sp.collect(Bd, xx), flush=True)
else:
    for name, xpow in (("L4_W11", 4), ("L4_H03", 12)):
        yc = ycoeffs(evaluate_row(Rg, rows[name], env))
        print(name, "y-degree", max(yc), "terms per y-power", {k: len(v) for k, v in sorted(yc.items())}, flush=True)
        for k in sorted(yc, reverse=True)[:1]:
            xc = {}
            for e, co in yc[k].items():
                xc.setdefault(e[ix], {})[e] = co
            print(f"  [y^{k}] x-powers:", sorted(xc), flush=True)
            for xp in sorted(xc, reverse=True)[:2]:
                print(f"  [y^{k} x^{xp}] =", sp.factor(show(xc[xp]).subs({sp.Symbol('y'): 1, sp.Symbol('x'): 1})),
                      flush=True)
print("time", round(time.time() - t0, 1), "s")
