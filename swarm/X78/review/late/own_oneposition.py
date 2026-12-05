"""Late X78 referee: own recomputation of proj6_surfaces.md, "A position component algebraic over t is also impossible".

Setting (the lane's): c algebraic over C(t) (H_j = E_t^j c / c, E_t = t d/dt), d transcendental, y = D log t,
w = D d. D = y E_t + w d/dd + (Dy) d/dy + (Dw) d/dw with Dy from level 2 and Dw solved from C3 (Bishop section,
own_core docstring). Weights d, y: 1, w: 2. For each row take the component of top weighted degree of the
*exact* row (full derivation, no principal truncation), check that it is (t, c)-monomial times a polynomial in
d, y, w, H free of delta and the profiles, put y = r d, w = z d^2, divide by d^top and set r = 0.
Then decide the ideal of the five faces (W11, H03, H30, W12, W21) with sympy's Groebner basis over QQ (not Singular)
and with msolve, and compare with the lane's transcript polynomials.
"""
import sys
import time
from pathlib import Path

import sympy as sp
from own_core import PARAMS, PR, laurent_terms, raw_rows, evaluate_row

NH = 9
t0 = time.time()
names = ["t", "c", "d", "y", "w", "delta", "Pw"] + [f"H{j}" for j in range(1, NH + 1)] + PARAMS
R = PR(names, inverses=("t", "c"))
t, c, d, y, w, delta = (R[k] for k in ("t", "c", "d", "y", "w", "delta"))
ti, ci = R.inv_of("t"), R.inv_of("c")
h = R["hF"]
H = [None] + [R[f"H{j}"] for j in range(1, NH + 1)]
R.set_log("t", y)
R.set_log("c", H[1]*y)
for j in range(1, NH):
    R.field[f"H{j}"] = y*(H[j + 1] - H[1]*H[j])
R.field["d"] = w
R.field["w"] = R["Pw"]           # placeholder for Dw, solved from C3 below
a = c + d - delta*t*R.c("1/2") - y*R.c("1/2")
b = a + delta*t
Da = h - a**2 - 2*delta*t*c
R.field["y"] = R.reduce(2*(R.D(c) + R.D(d)) - 2*Da - delta*t*y)
assert R.reduce(R.D(t) - t*y) == 0
rows = raw_rows()


def jets(n):
    env = {"K0": R.one, "Kb0": ti, "u0": R.one, "ub0": t, "g0": R.reduce(a), "gb0": R.reduce(b*ti)}
    for p in PARAMS:
        env[p] = R[p]
    DlogK = a - 2*c
    P, Pb = R.reduce(t*c), R.reduce(d*ti)
    for j in range(n + 1):
        env[f"Q{j}"], env[f"Qb{j}"] = P, Pb
        if j < n:
            P, Pb = R.reduce(R.D(P) + 2*DlogK*P), R.reduce(R.D(Pb) - 2*DlogK*Pb)
    return env


# solve C3 for Dw
c3 = evaluate_row(R, rows["C3"], jets(2))
ip = R.names.index("Pw")
assert c3.degree(ip) if hasattr(c3, "degree") else True
lin = c3.derivative(ip)
const = R.reduce(c3 - lin*R["Pw"])
assert lin.derivative(ip) == 0
print("C3 = alpha Dw + beta, alpha =", sp.factor(sp.sympify(str(lin).replace("^", "**"))), flush=True)
# alpha must be a monomial unit: 8 c t_i (Bishop section)
assert lin == 8*c*ti, lin
Dw = R.reduce(-const*t*ci*R.c("1/8"))
R.field["w"] = Dw
WT = {"d": 1, "y": 1, "w": 2}
idx = {k: R.names.index(k) for k in WT}


def wdeg(e):
    return sum(WT[k]*e[i] for k, i in idx.items())


def maxdeg(f):
    return max(wdeg(e) for e in laurent_terms(R, f))


print("weighted degrees: Dt", maxdeg(R.field["t"]), "Dd", maxdeg(R.field["d"]), "Dy", maxdeg(R.field["y"]),
      "Dw", maxdeg(Dw), "(<= own degree + 1: 1, 2, 2, 3)", flush=True)
assert maxdeg(R.field["y"]) <= 2 and maxdeg(Dw) <= 3
env = jets(5)
for j in range(6):
    print(f"Q{j}: deg {maxdeg(env[f'Q{j}'])}, terms {len(env[f'Q{j}'])}; Qb{j}: deg {maxdeg(env[f'Qb{j}'])}, "
          f"terms {len(env[f'Qb{j}'])}", flush=True)
r_, z_ = sp.symbols("r z")
faces = {}
for name in ("L4_W11", "L4_H03", "L4_H30", "L5_W12", "L5_W21"):
    f = evaluate_row(R, rows[name], env)
    terms = laurent_terms(R, f)
    top = max(wdeg(e) for e in terms)
    topt = {e: co for e, co in terms.items() if wdeg(e) == top}
    # group by the (t, c) monomial and the remaining non-(d,y,w,H) variables
    other = [i for i, n in enumerate(R.names[:len(R.names) - len(R.inv)]) if n not in ("d", "y", "w") and not
             (n[0] == "H" and n[1:].isdigit())]
    groups = {}
    for e, co in topt.items():
        key = tuple((R.names[i], e[i]) for i in other if e[i])
        groups.setdefault(key, {})[e] = co
    expr = 0
    (key, grp), = groups.items()
    for e, co in grp.items():
        term = sp.Rational(int(co.p), int(co.q))
        for i, k in enumerate(e):
            nm = R.names[i]
            if k and nm in ("d", "y", "w") or (k and nm[0] == "H" and nm[1:].isdigit()):
                term *= sp.Symbol(nm)**k
        expr += term
    dd, yy, ww = sp.symbols("d y w")
    norm = sp.expand(expr.subs({yy: r_*dd, ww: z_*dd**2})/dd**top)
    assert sp.Symbol("d") not in norm.free_symbols
    f0 = sp.expand(norm.subs(r_, 0))
    faces[name] = f0
    print(name, "top weighted degree", top, "unit", key, "terms", len(grp), "| r=0:", sp.factor(f0), flush=True)

# compare with the lane's transcript (up to a nonzero rational factor)
lane = {}
for line in (Path(__file__).resolve().parents[2] / "proj6_one_position.txt").read_text().splitlines():
    if line.startswith("terms"):
        lane[len(lane)] = sp.sympify(line.split(" ", 4)[4])
order = ["L4_W11", "L4_H03", "L4_H30", "L5_W12", "L5_W21"]
for k, nm in enumerate(order):
    ratio = sp.cancel(faces[nm]/lane[k])
    print("own/lane", nm, ratio, flush=True)
H1, H2 = sp.symbols("H1 H2")
gens = sorted(set().union(*[f.free_symbols for f in faces.values()]), key=str)
print("variables", gens, flush=True)
G = sp.groebner([faces[n] for n in order], *gens, order="grevlex", domain="QQ")
print("sympy groebner (QQ, grevlex):", list(G.exprs), flush=True)
for drop in order:
    sub = [faces[n] for n in order if n != drop]
    print("  without", drop, ":", list(sp.groebner(sub, *gens, order="grevlex", domain="QQ").exprs)[:3], flush=True)

# the cylinder step: W11/i as a polynomial in w (X75's cylinder input, recomputed here)
f = evaluate_row(R, rows["L4_W11"], env)
iw, iy, idd = R.names.index("w"), R.names.index("y"), R.names.index("d")
terms = laurent_terms(R, f)
print("W11/i: w-degree", max(e[iw] for e in terms), "; max weighted degree", max(wdeg(e) for e in terms), flush=True)


def coeff_expr(sel):
    expr = 0
    for e, co in terms.items():
        if sel(e):
            term = sp.Rational(int(co.p), int(co.q))
            for i, k in enumerate(e):
                if k and i not in (iw,):
                    term *= sp.Symbol(R.names[i])**k
            expr += term
    return sp.expand(expr)


w2 = coeff_expr(lambda e: e[iw] == 2)
print("[w^2] W11/i =", sp.factor(w2), flush=True)
w1 = coeff_expr(lambda e: e[iw] == 1 and e[iy] == 0)
w1h = sp.expand(w1.subs(sp.Symbol("H1"), sp.Rational(-1, 2)))
dd = sp.Symbol("d")
print("[w^1 y^0] W11/i at H1 = -1/2: d-degree", sp.degree(w1h, dd), "; top d-coefficient",
      sp.factor(sp.Poly(w1h, dd).LC()), flush=True)
w0 = coeff_expr(lambda e: e[iw] == 0 and e[iy] == 0)
print("[w^0 y^0] W11/i: d-degree", sp.degree(w0, dd), "; [w^1 y^0] d-degree", sp.degree(w1, dd), flush=True)
print("time", round(time.time() - t0, 1), "s")
