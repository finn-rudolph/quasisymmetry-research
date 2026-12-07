"""M154 second derivation, step 4 (iv): the exceptional amplitudes B = 1 and B = 4 from the chart faces.
B constant, so dB = B(2P - L) = 0: P = L/2, v = u/2, dv = du/2.  Scale l = L/X, U = u/X^2, E = d/X (E X = -X,
E l = U + l, du/X^3 = E U - 2U).  w11 has a constant pivot for U, so U = U(l) is a polynomial.  Then w30/X^2, w31/X^3
and J = E^2 f - 2 E f (f = profile-free part of c3 over X^2; c3 = f X^2 - omF X^2 - hFF with constant profiles) are
polynomials a(l), c(l), j(l) over Q that vanish at the residue value l.  If one of them is not the zero polynomial,
l is algebraic, hence constant, hence E l = U(l) + l = 0.  Survivors: common roots of a, c, j, U + l (fmpq_poly gcd).
Control: at B = 2 (inside the determinant chart) the same computation must return gcd 1 by step (iii).
"""
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_poly

X, L, u, du, A, P, v, dv, B = sp.symbols("X L u du A P v dv B")
l, U = sp.symbols("l U")
prof = sp.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
lay = {}
for ln in Path("swarm/M154/lane/second/chartlayers_h0.txt").read_text().splitlines():
    n, k, te, pp = ln.split("|")
    lay[(n, int(k))] = sp.sympify(pp)


def norm(f):
    f = sp.expand(f)
    amin = min(m[0] for m in sp.Poly(f, A).monoms())
    g = sp.expand(sp.expand(f / A**amin).subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    return g


e1, e2, r1 = norm(lay[("E1_A", 0)]), norm(lay[("E2_De", 0)]), norm(lay[("R1_W12", 0)])
c3 = sp.expand(8 * e1)
w11 = sp.expand(sp.cancel((8 * (4 * B + 1) * e1 - 512 * e2) / B))
w30 = sp.expand(2 * r1)
w31 = norm(sp.expand(lay[("R2_W21", 1)] - lay[("R1_W12", 1)]))
c30 = c3.subs(dict.fromkeys(prof, 0))


def fp(expr):
    pl = sp.Poly(sp.expand(expr), l)
    co = pl.all_coeffs()[::-1]
    return fmpq_poly([fmpq(int(sp.Rational(c).p), int(sp.Rational(c).q)) for c in co])


def run(Bv):
    Ud = sp.Symbol("Ud")
    sub = {B: Bv, L: l * X, P: l * X / 2, u: U * X**2, v: U * X**2 / 2, du: Ud * X**3, dv: Ud * X**3 / 2}
    def sc(f, d):
        g = sp.expand(sp.expand(f.xreplace(sub)) / X**d)
        assert not g.has(X)
        return g
    W = sc(w11, 2)
    piv = sp.diff(W, U)
    assert piv.is_number and piv != 0, piv
    Ul = sp.expand(-(W - piv * U) / piv)
    Udl = sp.expand(sp.diff(Ul, l) * (Ul + l) - 2 * Ul)
    a = sp.expand(sc(w30, 2).xreplace({U: Ul}))
    c = sp.expand(sc(w31, 3).xreplace({U: Ul, Ud: Udl}))
    f = sp.expand(sc(c30, 2).xreplace({U: Ul}))
    Ef = sp.expand(sp.diff(f, l) * (Ul + l))
    j = sp.expand(sp.diff(Ef, l) * (Ul + l) - 2 * Ef)
    fix = sp.expand(Ul + l)
    print(f"B = {Bv}: pivot of U in w11 = {piv}; U(l) = {Ul}")
    print("   a = w30/X^2 =", sp.factor(a)); print("   c = w31/X^3 =", sp.factor(c)); print("   j =", sp.factor(j)); print("   U + l =", sp.factor(fix))
    g = fp(a)
    for name, q in (("c", c), ("j", j)):
        g = g.gcd(fp(q))
    print("   gcd(a, c, j) =", g, "; all three nonzero polynomials:", a != 0, c != 0, j != 0)
    g2 = g.gcd(fp(fix))
    print("   gcd(a, c, j, U + l) =", g2, " roots:", sp.roots(sp.Poly(sp.sympify(str(g2).replace("^", "**").replace("x", "l")), l)) if g2.degree() > 0 else "none")
    return Ul, f


for Bv in (1, 4, 2):
    Ul, f = run(sp.Integer(Bv))
    if Bv == 4:
        for lv in (sp.Rational(4, 3), sp.Integer(4)):
            fv = f.xreplace({l: lv})
            print(f"   survivor l = {lv}: U = {Ul.xreplace({l: lv})}, f = {fv}: c3 = X^2 (f - omF) - hFF = 0 for transcendental X forces omF = {fv}, hFF = 0")
