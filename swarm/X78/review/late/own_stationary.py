"""Late X78 referee: own recomputation of proj6_surfaces.md, "The stationary position curve at omega_F=4".

Setting (the lane's): omega_F = 4, c, d algebraically dependent, q = cd, t and q independent; c, d, r = E_q log c
algebraic over C(q); W = D log q; D = y E_t + W E_q + (Dy) d/dy, E_t = t d/dt, E_q = q d/dq. x = t^(1/4).
Exact computation with the full derivation in the Bishop section (own_core docstring), no truncation in y.

Mode "c3": C3 with W a generic function (symbols W, Wt = E_t W, Wq = E_q W): the y-coefficients.
Mode "w11": W from the lane's formula plus C_* x (C_* algebraic over C(q): symbols C0, C1, ... = E_q^k C_*), check it
solves the y^1 equation of C3, then the y-coefficients of W11/i and H03, with their x^4 and x^12 parts.
"""
import sys
import time

import sympy as sp
from own_core import PARAMS, PR, laurent_terms, raw_rows, evaluate_row, to_sympy

NJ = 6
mode = sys.argv[1] if len(sys.argv) > 1 else "w11"
t0 = time.time()
names = ["x", "c", "d", "y", "delta"] + [f"r{k}" for k in range(NJ + 2)] + [f"C{k}" for k in range(NJ + 2)] \
    + ["Wg", "Wt", "Wq"] + PARAMS
R = PR(names, inverses=("x", "c", "d"))
x, c, d, y, delta = (R[k] for k in ("x", "c", "d", "y", "delta"))
xi, ci, di = R.inv_of("x"), R.inv_of("c"), R.inv_of("d")
h, g = R["hF"], R["omG"]
t, ti = x**4, xi**4
qi = ci * di
if mode == "c3":
    W = R["Wg"]
    R.field["Wg"] = y * R["Wt"] + W * R["Wq"]        # D W = y E_t W + W E_q W; second derivatives not needed in C3
else:
    W = 2*(c + d) - delta*g*(c - d)*qi*R.c("1/2") + (3*(c + d) + 2*h*g)*qi*ti*R.c("1/20") + R["C0"]*x
    for k in range(NJ + 1):
        R.field[f"C{k}"] = W * R[f"C{k+1}"]
W = R.reduce(W)
R.set_log("x", y * R.c("1/4"))
R.set_log("c", R["r0"] * W)
R.set_log("d", (1 - R["r0"]) * W)
for k in range(NJ + 1):
    R.field[f"r{k}"] = W * R[f"r{k+1}"]
a = c + d - delta*t*R.c("1/2") - y*R.c("1/2")
b = a + delta*t
Da = h - a**2 - 2*delta*t*c
Dc, Dd = R.D(c), R.D(d)
R.field["y"] = R.reduce(2*(Dc + Dd) - 2*Da - delta*t*y)     # y = Dt/t = 2(c+d) - 2a - delta t
# consistency: D(t)/t = y with t = x^4
assert R.reduce(R.D(t) - t*y) == 0
env = {"K0": R.one, "Kb0": ti, "u0": R.one, "ub0": t, "g0": a, "gb0": R.reduce(b*ti)}
for p in PARAMS:
    env[p] = R[p]
env["omF"] = R.c(4)
DlogK = a - 2*c
P, Pb = R.reduce(t*c), R.reduce(d*ti)
for j in range(5):
    env[f"Q{j}"], env[f"Qb{j}"] = P, Pb
    P, Pb = R.reduce(R.D(P) + 2*DlogK*P), R.reduce(R.D(Pb) - 2*DlogK*Pb)
print("jets done", round(time.time() - t0, 1), "s; terms of Q4, Qb4:", len(env["Q4"]), len(env["Qb4"]), flush=True)
rows = raw_rows()
iy = R.names.index("y")
ix = R.names.index("x")


def ycoeffs(f):
    out = {}
    for e, co in laurent_terms(R, f).items():
        out.setdefault(e[iy], {})[e] = co
    return out


def show(dct):
    expr = 0
    for e, co in dct.items():
        term = sp.Rational(int(co.p), int(co.q))
        for nm, k in zip(R.names, e):
            if k:
                term *= sp.Symbol(nm)**k
        expr += term
    return expr


if mode == "c3":
    f = evaluate_row(R, rows["C3"], env)
    yc = ycoeffs(f)
    for k in sorted(yc, reverse=True):
        print(f"C3 [y^{k}] =", sp.factor(show(yc[k]).subs(sp.Symbol("y"), 1)), flush=True)
    # the lane's Euler equation (8 E_t - 2) W = -4(c+d) + delta g (c-d)/q - [3(c+d)/2 + Hg]/(q t)
    Wg, Wt = sp.symbols("Wg Wt")
    cc, dd, dl, hh, gg, xx = sp.symbols("c d delta hF omG x")
    lane = 8*Wt - 2*Wg + 4*(cc + dd) - dl*gg*(cc - dd)/(cc*dd) + (sp.Rational(3, 2)*(cc + dd) + hh*gg)/(cc*dd*xx**4)
    y1 = show(yc[1]).subs(sp.Symbol("y"), 1)
    print("C3 [y^1] / lane Euler form =", sp.factor(sp.cancel(y1/lane)), flush=True)
else:
    # the y^1 coefficient of C3 vanishes for this W
    f = evaluate_row(R, rows["C3"], env)
    yc = ycoeffs(f)
    print("C3 y-degrees present:", sorted(yc), flush=True)
    for k in sorted(yc, reverse=True):
        print(f"  C3 [y^{k}] terms:", len(yc[k]), "; zero" if not yc[k] else "", flush=True)
    for name, xpow in (("L4_W11", 4), ("L4_H03", 12)):
        f = evaluate_row(R, rows[name], env)
        yc = ycoeffs(f)
        top = max(yc)
        print(name, "y-degree", top, "terms per y-power", {k: len(v) for k, v in sorted(yc.items())}, flush=True)
        for k in sorted(yc, reverse=True)[:2]:
            xc = {}
            for e, co in yc[k].items():
                xc.setdefault(e[ix], {})[e] = co
            print(f"  [y^{k}] x-powers:", sorted(xc), flush=True)
            if xpow in xc:
                print(f"  [y^{k} x^{xpow}] =", sp.factor(show(xc[xpow]).subs({sp.Symbol('y'): 1, sp.Symbol('x'): 1})),
                      flush=True)
print("time", round(time.time() - t0, 1), "s")
