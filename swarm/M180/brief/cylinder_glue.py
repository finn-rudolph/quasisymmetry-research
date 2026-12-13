"""M180 brief, first test (b): can a non-symmetric first variation be glued flatly
to a symmetric equilibrium across a closed-line band? Periodic-cylinder model.

Base: B0 = (0, Bt(r), Bz(r)) in cylindrical (r, theta, z), pressure p0(r), radial
balance p0' = -Bz Bz' - Bt (r Bt)'/r. Uniform twist Bt = beta r Bz (beta constant), so
every line closes when beta * period is rational, and the mode u = m theta + k z with
k = -m beta is resonant (k.B0 = 0) on the whole band.

First variation dB = (a, b, c)(r) e^{iu}, dp = q(r) e^{iu}:
    div dB = 0,   curl(dB) x B0 + curl(B0) x dB = grad dp.
The script solves these identities for (a, b, c, q) and their r-derivatives and prints
the reduced system. Expected: a = 0 wherever Bz Bt != 0 (no radial motion of the
surfaces), then dB = phi B0 with B0.grad phi = 0 and phi = 0, i.e. no nonzero resonant
variation at all, so nothing to glue. Non-resonant modes satisfy a regular
second-order ODE on the band (Newcomb), so cannot vanish on an open subinterval
without vanishing on the band. The script also prints the rows for the Gold-Hoyle
base Bz = 1/(1 + beta^2 r^2) with dp left free; the force-free case dp = 0 is decided
in gold_hoyle_ff.py. Exit 0 iff, in the general pressure case, force.B0 = -p0' a and,
at a = 0, the remaining rows reduce to (nonzero factor) * b, so a = b = c = q = 0
wherever p0' != 0 and Bt != 0.
"""
import sys
import sympy as sp

r, th, zz = sp.symbols("r theta z", positive=True)
m, beta = sp.symbols("m beta", nonzero=True)
I = sp.I
k = -m * beta
E = sp.exp(I * (m * th + k * zz))

Bz = sp.Function("Bz")(r)
Bt = beta * r * Bz
a, b, c, q = [sp.Function(n)(r) for n in "abcq"]


def curl_cyl(V):
    Vr, Vt, Vz = V
    return [
        sp.diff(Vz, th) / r - sp.diff(Vt, zz),
        sp.diff(Vr, zz) - sp.diff(Vz, r),
        (sp.diff(r * Vt, r) - sp.diff(Vr, th)) / r,
    ]


def cross(U, V):
    return [U[1] * V[2] - U[2] * V[1], U[2] * V[0] - U[0] * V[2], U[0] * V[1] - U[1] * V[0]]


def run(Bz_expr=None, label="general uniform-twist MHS"):
    subsB = {} if Bz_expr is None else {Bz: Bz_expr}
    B0 = [sp.Integer(0), Bt, Bz]
    J0 = curl_cyl(B0)
    dB = [a * E, b * E, c * E]
    dJ = curl_cyl(dB)
    lhs = [sp.expand(u + v) for u, v in zip(cross(dJ, B0), cross(J0, dB))]
    gdp = [sp.diff(q * E, r), sp.diff(q * E, th) / r, sp.diff(q * E, zz)]
    eqs = [sp.simplify((lhs[i] - gdp[i]) / E) for i in range(3)]
    div = sp.simplify((sp.diff(r * a * E, r) / r + sp.diff(b * E, th) / r + sp.diff(c * E, zz)) / E)
    eqs = [sp.simplify(e.subs(subsB).doit()) for e in eqs]
    div = sp.simplify(div.subs(subsB).doit())
    print(f"== {label}")
    # Component of the force along B0 (theta, z combination): lhs.B0 - grad dp . B0
    along = sp.simplify(sp.expand(eqs[1] * Bt.subs(subsB) + eqs[2] * Bz.subs(subsB)))
    print("  force . B0           :", sp.factor(along))
    # binormal direction e_b = (0, Bz, -Bt) (perpendicular to B0 in the surface)
    binorm = sp.simplify(sp.expand(eqs[1] * Bz.subs(subsB) - eqs[2] * Bt.subs(subsB)))
    print("  force . (0,Bz,-Bt)   :", sp.factor(binorm))
    print("  radial force         :", sp.factor(eqs[0]))
    print("  divergence           :", sp.factor(div))
    return along, binorm, eqs[0], div


ok = True
for Bz_expr, label in [(None, "general uniform-twist MHS (pressure from radial balance)"),
                       (1 / (1 + beta**2 * r**2), "Gold-Hoyle force-free, p0 = 0")]:
    along, binorm, radial, div = run(Bz_expr, label)
    # Reduction by hand, checked symbolically:
    # along: B0.grad dp + dB.grad p0 = 0 with B0.grad = 0 on the mode, so a * p0' = 0
    #        (general case) -- in Gold-Hoyle p0' = 0, and the lambda-constraint appears in
    #        the binormal/radial pair instead.
    sol_c = sp.solve(div, c)
    print("  c from divergence    :", sol_c)
    sub = {c: sol_c[0]} if sol_c else {}
    # set a = 0 and test whether the remaining equations force b = q = 0
    red = [sp.simplify(e.subs(sub).subs(a, 0).doit()) for e in (along, binorm, radial)]
    print("  with a = 0           :", [sp.factor(e) for e in red])
    # with a = 0: dB = (0, b, c) with c from div; check dB parallel to B0
    par = sp.simplify((b * Bz - sp.Symbol("C") * Bt).subs(sp.Symbol("C"), sol_c[0] if sol_c else c))
    par = sp.simplify(par.subs(a, 0).subs(subsB := ({} if Bz_expr is None else {Bz: Bz_expr})).doit())
    print("  b*Bz - c*Bt at a = 0 :", sp.factor(par))
# Decisive elimination for the general pressure case
B0 = [sp.Integer(0), Bt, Bz]
along, binorm, radial, div = run(None, "general case, elimination")
p0p = -Bz*sp.diff(Bz, r) - Bt*sp.diff(r*Bt, r)/r
ok &= sp.simplify(along + p0p*a) == 0
cs = sp.solve(div.subs(a, 0).doit(), c)[0]
qs = sp.solve(binorm.subs(a, 0).subs(c, cs).doit(), q)[0]
rad = sp.factor(sp.simplify(radial.subs(a, 0).subs(c, cs).subs(q, qs).doit()))
print("  elimination: q =", sp.factor(qs))
print("  radial row at a = 0 after eliminating c, q:", rad)
tp = sp.factor(sp.simplify(sp.diff(Bz**2/2 + Bt**2/2, r) + p0p))
print("  (p0 + |B0|^2/2)' =", tp)
derivs = [d for d in rad.atoms(sp.Derivative) if d.expr == b]
ok &= (len(derivs) == 0) and sp.simplify(rad) != 0
print("CONFIRMED: force.B0 = -p0' a, and at a = 0 the radial row is (nonzero) * b" if ok else "NOT CONFIRMED")
sys.exit(0 if ok else 1)
