"""Referee checks for X113 (proof referee, not the lane).

A. Replay both generators with their writes captured (no file in lean/ is touched)
   and compare the SHA-256 of the output with the register rows.
B. Read M154's symbolic faces (`swarm/M154/lane/faces_hsym.txt`, the generator's input)
   and test the statements of four sorry lemmas against them:
   B1 subwall_linear_forms: the zeroth order of C3, H30, H40 vanishes on SubwallProfile,
      and the first order is the Lean matrix (rows 4 C3, 6 H30, 24 H40), the rest being
      of order two in (n, Dn, B), or carrying beta*B*s or B*R.
   B2 unit_amplitude_faces: at B = 1, P = L/2, the W11 pivot, W30 and W31 give the two
      displayed residue equations.
   B3 four_amplitude_slope: at B = 4, P = L/2, the iterated invariant gcd of
      W30, W31, H33 and q''' in Q(X, h)[L] is 3L - 4X.
   B4 four_amplitude_profile: at B = 4, L = 4X/3, P = 2X/3 the coefficient ideal of the
      thirteen faces equals WallProfile (h = 1 and h = 3).
Run from the repository root: swarm/sw run X113 swarm/X113/review/verify_x113.py
"""
import hashlib
import importlib.util
import pathlib
import sys

import sympy as sp

ROOT = pathlib.Path.cwd()
OK = True


def report(name, cond, detail=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (": " + detail if detail else ""))


# ---------------------------------------------------------------- A. generators
captured = {}
_orig = pathlib.Path.write_text


def _capture(self, data, *a, **k):
    captured[self.name] = data
    return len(data)


def run_generator(rel):
    spec = importlib.util.spec_from_file_location(pathlib.Path(rel).stem, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.main()


pathlib.Path.write_text = _capture
try:
    run_generator("lean/gen/regular_polar_faces.py")
    run_generator("lean/gen/regular_wall_minor.py")
finally:
    pathlib.Path.write_text = _orig

REGISTER = {
    "RegularPolarFaces.lean": "e0c16d3a5069e0ebe8f7050087480cb5994afc84f954271c1f7e5b5dd88e04bf",
    "RegularWallMinor.lean": "99bda5d94d57ad6678b31822ea363a236141658fe4057984c3b2b84a3efd29b0",
}
for name, want in REGISTER.items():
    got = hashlib.sha256(captured[name].encode()).hexdigest()
    disk = hashlib.sha256((ROOT / "lean/QS/Data" / name).read_bytes()).hexdigest()
    report(f"A replay {name}", got == want == disk, got)

# ---------------------------------------------------------------- B. faces
faces = {}
for line in (ROOT / "swarm/M154/lane/faces_hsym.txt").read_text().splitlines():
    key, data = line.split("|")
    faces["W11" if key == "L4_W11" else key] = sp.sympify(data)

B, L, P, X, u, du, v, dv, h = sp.symbols("B L P X u du v dv h")
hFF, hFFF, hFFFF, omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG = sp.symbols(
    "hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG")
CONSTS = [hFF, hFFF, hFFFF, omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG]
allowed = {B, L, P, X, u, du, v, dv, h, *CONSTS}
report("B0 face symbols", all(f.free_symbols <= allowed for f in faces.values()),
       ", ".join(sorted(str(s) for f in faces.values() for s in f.free_symbols - allowed)))

# B1 ------------------------------------------------------------------
n, n1, e, R, x = sp.symbols("n n1 e R x")   # e = beta*B*s, R = DP - P(x-P)
lean_rows = {"C3": (4, [6*x, 2, h - 4*P**2 - 6*P*x]),
             "H30": (6, [110*x, 38, 2*x**2 + 23*h - 76*P**2 - 98*P*x]),
             "H40": (24, [1570*x, 558, 36*x**2 + 383*h - 1116*P**2 - 1258*P*x])}
profile = {omF: 4, hFF: 5*h, lFG: -2*omG, lFF: -4 - h*lGG, hFFF: 11*h, mFGG: -4*lGG,
           mFFF: 8 + 3*h*lGG, hFFFF: 6*h, mFFG: 6*omG}
cases = {"h=0": {h: 0}, "omG=mGGG=0": {omG: 0, mGGG: 0}}
tt = sp.symbols("tt")
for cname, extra in cases.items():
    for row, (scale, entries) in lean_rows.items():
        f = faces[row].subs({X: x}).subs({L: 2*x + n, u: 2*(h - x**2) + n1 + 2*e,
                                          v: P*(x - P) + R})
        f = sp.expand(scale * f.subs(profile).subs(extra))
        # grade the small symbols
        g = sp.expand(f.subs({n: tt*n, n1: tt*n1, B: tt*B, e: tt*e, R: tt*R}))
        p = sp.Poly(g, tt)
        c0 = p.coeff_monomial(1)
        c1 = sp.expand(p.coeff_monomial(tt))
        want = sp.expand(sum(sp.expand(sp.sympify(c).subs(extra)) * w for c, w in zip(entries, (n, n1, B))))
        rest = sp.expand(c1 - want)
        restR = sp.expand(rest.coeff(R))
        rest_e = sp.expand(rest - restR*R)
        ok = c0 == 0 and restR == 0 and sp.expand(rest_e - rest_e.coeff(e)*e) == 0
        report(f"B1 {row} first order [{cname}]", ok,
               f"order0={c0}, linear minus Lean row = {rest}")

# B2 ------------------------------------------------------------------
def deriv(expr, dL, dXv):
    return sp.expand(sp.diff(expr, L)*dL + sp.diff(expr, X)*dXv)


dX = h - X**2
sub1 = {B: 1, P: L/2, v: u/2, dv: du/2}
w11 = sp.expand(faces["W11"].subs(sub1))
usol = sp.solve(w11, u)
report("B2 W11 pivot at B=1 is linear in u", len(usol) == 1, str(usol))
uu = sp.simplify(usol[0])
duu = sp.simplify(deriv(uu, uu, dX))
w30 = sp.factor(sp.together(faces["W30"].subs(sub1).subs({u: uu})))
w31 = sp.factor(sp.together(faces["W31"].subs(sub1).subs({du: duu}).subs({u: uu})))
E1 = L**2 - 2*L*X + 2*X**2 - 2*h
E2 = 4*L**3 - 18*L**2*X + 28*L*X**2 - 4*h*L - 17*X**3 + 9*h*X
q1 = sp.cancel(w30 / E1)
report("B2 W30 = unit * E1", q1.free_symbols <= {X, h} and q1 != 0, f"W30/E1 = {q1}")
num31 = sp.numer(sp.together(w31))
rem31 = sp.rem(sp.Poly(num31, L), sp.Poly(E1, L))
remE2 = sp.rem(sp.Poly(E2, L), sp.Poly(E1, L))
ratio = sp.cancel(rem31.as_expr() / remE2.as_expr())
report("B2 W31 = unit * E2 mod E1", ratio.free_symbols <= {X, h} and ratio != 0,
       f"ratio = {sp.factor(ratio)}; W31 numerator {sp.factor(num31)}")

# B3 ------------------------------------------------------------------
sub4 = {B: 4, P: L/2, v: u/2, dv: du/2}
w11 = sp.expand(faces["W11"].subs(sub4))
u4 = sp.solve(w11, u)
report("B3 W11 pivot at B=4 is linear in u", len(u4) == 1, str(u4))
u4 = sp.simplify(u4[0])
du4 = sp.simplify(deriv(u4, u4, dX))


def red(name):
    return sp.numer(sp.together(faces[name].subs(sub4).subs({du: du4}).subs({u: u4})))


qexpr = sp.expand(faces["C3"].subs(sub4).subs({u: u4})
                  + X**2*omF + 2*X*h*omG + hFF)            # C3 = rest - q(X), q = omF X^2 + 2 h omG X + hFF
report("B3 C3 profile part is q(X)", not (qexpr.free_symbols & {omF, omG, hFF}))
q_d = qexpr
for _ in range(3):
    q_d = sp.cancel(deriv(q_d, u4, dX) / dX)        # d/dX along the residue curve
cands = [red("W30"), red("W31"), red("H33"), sp.numer(sp.together(q_d))]
g = sp.Poly(0, L, domain=sp.QQ.frac_field(X, h))
for c in cands:
    g = sp.gcd(g, sp.Poly(c, L, domain=sp.QQ.frac_field(X, h)))
for _ in range(6):
    if g.degree() <= 0:
        break
    ge = g.as_expr()
    g1 = sp.numer(sp.together(deriv(ge, u4, dX)))
    g2 = sp.gcd(g, sp.Poly(g1, L, domain=g.domain))
    if g2.degree() == g.degree():
        break
    g = g2
gm = sp.factor(g.monic().as_expr())
report("B3 invariant divisor at B=4 is L - 4X/3", sp.expand(gm - (L - sp.Rational(4, 3)*X)) == 0,
       str(gm))

# B4 ------------------------------------------------------------------
Lb, Pb = sp.Rational(4, 3)*X, sp.Rational(2, 3)*X
ub = sp.expand(deriv(Lb, 0, dX))
dub = sp.expand(sp.diff(ub, X)*dX)
subp = {B: 4, L: Lb, P: Pb, u: ub, du: dub, v: ub/2, dv: dub/2}
wall_profile = [hFF - 3*h, hFFF - 3*h, omF, omG, lFG, hFFFF, mFFG, mFGG, mGGG,
                3*lFF - mFFF, lFF + h*lGG]
for hv in (1, 3):
    eqs = []
    for name, f in faces.items():
        ex = sp.expand(f.subs(subp).subs(h, hv))
        eqs += [c for c in sp.Poly(ex, X).coeffs()]
    G1 = sp.groebner([sp.expand(q) for q in eqs if q != 0], *CONSTS, order="lex", domain=sp.QQ)
    G2 = sp.groebner([sp.expand(w.subs(h, hv)) for w in wall_profile], *CONSTS, order="lex", domain=sp.QQ)
    report(f"B4 thirteen faces at B=4, L=4X/3 give WallProfile (h={hv})",
           all(G1.contains(q) for q in G2.exprs) and all(G2.contains(q) for q in G1.exprs),
           f"{len(G1.exprs)} generators: {G1.exprs}")

print("ALL PASS" if OK else "SOME FAILED")
sys.exit(0 if OK else 1)
