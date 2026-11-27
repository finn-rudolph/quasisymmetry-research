# Last updated 2026-11-27 16:08 by the referee of X51 (Claude Opus 5.5)
"""Independent derivation of D0's map: equate qexp's chi (M31's exporter, raw adapted variables) with M40's chi
(X45's rows_q symbol solves, coordinates e3_*, e4_*) to total degree 4, after M31's frame (x, y, z) = M40's (x, z, -y),
and solve for qexp's raw variables. Does not use the lane's dictionary.py, M64's line dictionary or u."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "X45"))
sys.path.insert(0, str(ROOT / "swarm" / "M31"))
from flint import fmpq_mpoly_ctx, fmpq, Ordering
from rows_q import Symbol, residual, gradient_component, accumulate
import qexp

raw = ["a2v", "a3v", "s1v", "nr2", "nr3", "ni2", "ni3"]
names = ["h", "g", "s"] + [f"e3_{j}" for j in range(4)] + [f"e4_{j}" for j in range(5)] + raw
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, ctx.gens()))
h, g, s = G["h"], G["g"], G["s"]
ZERO = ctx.from_dict({})

# M40 side
B = {2: [{(0, 1, 0): h, (0, 0, 1): 1}, {(1, 0, 0): h}, {(1, 0, 0): 1}]}
u = {2: [{(0, 1, 0): h-g/2, (0, 0, 1): 1}, {(1, 0, 0): 2*s-h+g/2}, {(1, 0, 0): -1}]}
chiM = {(0, 0, 1): ZERO + 1, (1, 1, 0): h, (1, 0, 1): ZERO + 1}
for level in (3, 4):
    t = Symbol(level)
    var = [G[f"e{level}_{j}"] for j in range(len(t.fc))]
    ch, u[level] = t.solve(residual(level, B, u), var)
    B[level] = [gradient_component(ch, j) for j in range(3)]
    for m, c in ch.items():
        accumulate(chiM, m, c)
# stage-5 conditions of M40 (rows_q's Ccal = Laplacian(d_z e_dot + e_br,z))
rows = residual(5, B, u)
tmp = gradient_component(rows[4], 2)
for m, c in rows[3].items():
    accumulate(tmp, m, c)
R5 = {}
for a in range(3):
    for m, c in gradient_component(gradient_component(tmp, a), a).items():
        accumulate(R5, m, c)
R5 = {m: c for m, c in R5.items() if c != 0}

# qexp side, symbolic h0, g0, s0
Q = qexp.QEng(5, h0="sym", g0="sym", s0="sym", verbose=False)
(chiQ, _), ls = Q.chi_at_stage(4)
qmap = {"h0": "h", "g0": "g", "s0": "s"}
def conv(f):
    out = ctx.from_dict({})
    for mon, co in zip(f.monoms(), f.coeffs()):
        term = ctx.from_dict({}) + co
        for i, e in enumerate(mon):
            if e:
                nm = Q.names[i]
                term *= G[qmap.get(nm, nm)]**e
        out += term
    return out
chiQ31 = {k: conv(v) for k, v in chiQ.items()}
# M31 (x, y, z) = M40 (x, z, -y): x^i y31^j z31^k = x^i z^j (-y)^k
chiQ40 = {}
for (i, j, k), v in chiQ31.items():
    accumulate(chiQ40, (i, k, j), v*(-1)**k)

eqs = []
for d in range(0, 5):
    keys = set(m for m in list(chiM)+list(chiQ40) if sum(m) == d)
    for m in sorted(keys):
        diff = chiQ40.get(m, ZERO) - chiM.get(m, ZERO)
        if diff != 0:
            eqs.append((d, m, diff))
print("nonzero coefficient differences by degree:", {d: sum(1 for e in eqs if e[0] == d) for d in range(5)})
for d, m, diff in eqs:
    if d <= 2:
        print("  low-degree mismatch", m, diff)
# the differences are affine in the raw variables: solve
import sympy as sp
sy = {n: sp.Symbol(n) for n in names}
def tosym(f):
    return sp.sympify(str(f).replace("^", "**"), locals=sy)
E = [sp.expand(tosym(diff)) for d, m, diff in eqs]
solve_for = ["a2v", "a3v", "s1v", "nr2", "nr3"]
sol = sp.solve(E, [sy[n] for n in solve_for], dict=True)
print("solutions (chi to degree 4 fixes a2v+ni2, a3v+ni3, s1v, nr2, nr3; ni2, ni3 stay free):", len(sol))
sol = sol[0]
for n in solve_for:
    print(n, "=", sp.expand(sol[sy[n]]))
resid = [sp.expand(e.subs(sol)) for e in E]
print("all coefficient equations satisfied identically:", all(r == 0 for r in resid))
# ni2, ni3 from the 3-jet of the witness on the line (qexp's u* = N/W: ref_u3jet.py; X45's witness = u* below degree 9)
uy2 = tosym(u[3][1].get((2, 0, 0), ZERO)); uz2 = tosym(u[3][2].get((2, 0, 0), ZERO))
uy3 = tosym(u[4][1].get((3, 0, 0), ZERO)); uz3 = tosym(u[4][2].get((3, 0, 0), ZERO))
uxxy = tosym(u[3][0].get((1, 1, 0), ZERO))
print("M40 witness: [x^2]u_y =", uy2, " [x^3]u_y =", uy3, " [x^2]u_z =", uz2, " [x^3]u_z =", sp.expand(uz3))
nis = {sy["ni2"]: -uy2, sy["ni3"]: -uy3}
sol = {k: sp.expand(v.subs(nis)) for k, v in sol.items()}
sol[sy["ni2"]] = -uy2; sol[sy["ni3"]] = -uy3
print("consistency: chi-derived nr2 = [x^2]u_z(witness):", sp.expand(sol[sy["nr2"]] - uz2) == 0,
      "; chi-derived nr3 = [x^3]u_z(witness):", sp.expand(sol[sy["nr3"]] - uz3) == 0,
      "; [xy]u_x = 2 s1 + 2 ni2 - 2 s:", sp.expand(uxxy - 2*sol[sy["s1v"]] - 2*sol[sy["ni2"]] + 2*sy["s"]) == 0)
# compare with X51's map (theorem.md / dictionary.txt)
H, Gg, S = sy["h"], sy["g"], sy["s"]
a, b, c, dd = [sy[f"e3_{j}"] for j in range(4)]
e42, e44 = sy["e4_2"], sy["e4_4"]
lane = {
    "s1v": S + b - c, "nr2": -dd - 2*H*S, "ni2": -b, "ni3": -e42,
    "nr3": sp.Rational(-1, 3)*e44 + sp.Rational(16, 3)*dd**2
    + (16*H**2 + 8*S**2 + 4*Gg*S + 8*H*S - 8*H*Gg - 2)*dd/3
    + (sp.Rational(4, 3)*S + Gg/6 + 3*H)*c + (Gg/6 - H)*b
    + Gg*S/6 - sp.Rational(4, 3)*H*Gg*S**2 - sp.Rational(2, 3)*H*Gg**2*S + sp.Rational(4, 3)*H**2*S**2
    + sp.Rational(4, 3)*H**3*S,
}
for n in ("s1v", "nr2", "ni2", "ni3"):
    print(n, "agrees with X51:", sp.expand(sol[sy[n]] - lane[n]) == 0)
dnr3 = sp.expand(sol[sy["nr3"]] - lane["nr3"])
print("nr3(raw) - nr3(X51) =", dnr3)
# compare with the stage-5 rows of M40
for m, cR in sorted(R5.items()):
    r = sp.expand(tosym(cR))
    q = sp.cancel(dnr3 / r)
    if q.is_number:
        print("  = (%s) * R5%s" % (q, m))
print("stage-5 monomials:", sorted(R5))
print("R5[(0,0,1)] =", sp.expand(tosym(R5.get((0, 0, 1), ZERO))))
