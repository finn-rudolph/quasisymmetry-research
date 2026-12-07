"""M154 second derivation, step 2: compare the second-order chart faces with the first test's engine faces
(swarm/M154/brief/faces_h0.txt).  Prints normalized chart faces (divided by the lowest power of A, B = A^2)."""
from pathlib import Path
import sympy as sp

X, L, u, du, A, P, v, dv, B, b = sp.symbols("X L u du A P v dv B b")
eng = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in Path("swarm/M154/brief/faces_h0.txt").read_text().splitlines())}
lay = {}
for ln in Path("swarm/M154/lane/second/chartlayers_h0.txt").read_text().splitlines():
    n, k, te, p = ln.split("|")
    lay[(n, int(k))] = sp.sympify(p)


def norm(f):
    f = sp.expand(f)
    pa = sp.Poly(f, A)
    par = {m[0] % 2 for m in pa.monoms()}
    assert len(par) == 1, par
    amin = min(m[0] for m in pa.monoms())
    g = sp.expand(sp.expand(f / A**amin).subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    return amin, g


mine = {}
for n in ("E1_A", "E2_De", "R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"):
    amin, g = norm(lay[(n, 0)])
    mine[n] = g
    print(n, "A-power", amin, "degree in B", sp.degree(g, B), "terms", len(sp.Add.make_args(g)))
print()
print("E1_A / C3 =", sp.cancel(mine["E1_A"] / eng["C3"]))
print("R1_W12 / W30 =", sp.cancel(mine["R1_W12"] / eng["W30"]))
print("R2_W21 / W30 =", sp.cancel(mine["R2_W21"] / eng["W30"]))
print("E2_De =", mine["E2_De"])
print("R0_Xi =", mine["R0_Xi"])
# E2: try combination alpha*C3 + beta*W11 with polynomial multipliers found by solving on (u, v)-coefficients
for name in ("E2_De", "R0_Xi"):
    g = mine[name]
    cu, cv = sp.diff(g, u), sp.diff(g, v)
    assert not cu.has(u, v) and not cv.has(u, v)
    M = sp.Matrix([[sp.diff(eng[k], u) for k in ("C3", "L4_W11")], [sp.diff(eng[k], v) for k in ("C3", "L4_W11")]])
    sol = M.solve(sp.Matrix([cu, cv]))
    al, be = [sp.factor(sp.cancel(s)) for s in sol]
    rest = sp.factor(sp.cancel(g - al * eng["C3"] - be * eng["L4_W11"]))
    print(name, "= (", al, ") C3 + (", be, ") W11 + rest;  rest =", rest)
    if name == "R0_Xi":
        print("   rest / H30 =", sp.factor(sp.cancel(rest / eng["H30"])))
