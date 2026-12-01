"""Referee check (X62): which constant-b magnetic motions solve Phat = 0, read directly from the statement's polynomial.

On the flow  x' = (2y - b)y - w/4, y' = (b - 2y)x, u' = -2ux, m' = 2uy  with b CONSTANT (w = 1/u), E = x^2+y^2+w/4 is
conserved. The jets p_j = d^j(x + iy) are computed by this vector field, substituted into Phat (no reduced moments,
no bridge identity), and the result is factored. X62 claims: at aF = aG = 0 the non-helical moving solutions are
exactly these motions with H := 2E^2 - b S = 0, S = r b + w y/2, and only for dFG = dGG = aFFF = 0.
"""
import sympy as sp

from phat import CONSTS, P, Q, load_phat, m, u

aF, aG, dFG, dGG, eta, aFF, aFFF = CONSTS
x, y, b, uu, mm = sp.symbols("x y b uu mm", real=True)
w = 1 / uu
field = {x: (2 * y - b) * y - w / 4, y: (b - 2 * y) * x, uu: -2 * uu * x, mm: 2 * uu * y}


def D(f):
    return sp.together(sum(sp.diff(f, v) * rhs for v, rhs in field.items()))


phat = load_phat()
jets = [x + sp.I * y]
for _ in range(4):
    jets.append(D(jets[-1]))
sub = {P[j]: jets[j] for j in range(5)}
sub.update({Q[j]: sp.conjugate(jets[j]) for j in range(5)})
sub.update({u: uu, m: mm})
sub0 = dict(sub)
sub0.update({aF: 0, aG: 0})
val = sp.expand(sp.together(phat.xreplace(sub0)) * uu**3)
re = sp.expand((val + sp.conjugate(val)) / 2)
im = sp.expand((val - sp.conjugate(val)) / (2 * sp.I))
r = x**2 + y**2
E = r + w / 4
S = r * b + w * y / 2
H = sp.expand((2 * E**2 - b * S) * uu**2)
print("eta, aFF absent at aF = aG = 0:", not (val.has(eta) or val.has(aFF)))
# Im part: should be d/ds of the first moment C = u a' + dFG m + dGG j with a = 0: dFG m' + dGG j'.
j = (mm**2 + uu**2) / 2
C_dot = sp.expand((dFG * D(mm) + dGG * D(j)) * uu**3)
w_im = sp.expand(sp.together(im / uu**3 / uu) )  # w Im Phat (val was Phat * u^3)
print("w Im Phat / 8 - C' on constant-b flow:", sp.simplify(w_im / 8 - C_dot / uu**3))
# Re part at dFG = dGG = 0: should be 4 aFFF + 8 K' with K = u T' and T = uH - m a = u H (H constant on the flow).
Hfull = 2 * E**2 - b * S
Kprime = sp.together(D(uu * D(uu * Hfull)))
print("Re Phat - (4 aFFF + 8 (u (u H)')') on the flow:", sp.simplify(re.subs({dFG: 0, dGG: 0}) / uu**3 - 4 * aFFF - 8 * Kprime))
# So with aFFF = 0, Re Phat = 8 (u (uH)')' = 8 H (u u')' on the flow, since H is constant.
print("(u u')' on the flow:", sp.factor(D(uu * D(uu))))

# Helices: x = 0, y constant, b = 2y - w/(4y): then (u u')' = 0 as well.
print("(u u')' at a helix state:", sp.simplify(D(uu * D(uu)).subs(x, 0).subs(b, 2 * y - w / (4 * y))))
# Negative control: at a generic non-helical state with H != 0, Re Phat != 0 (aFFF = 0).
pt = {x: sp.Rational(1, 3), y: sp.Rational(-2, 5), uu: sp.Rational(3, 7), b: sp.Rational(5, 4)}
print("control: H at a random state:", (2 * E**2 - b * S).subs(pt), "  Re Phat there (aFFF = dFG = dGG = 0):",
      sp.nsimplify((re / uu**3).subs({dFG: 0, dGG: 0, aFFF: 0}).subs(pt)))
# Positive check: choose a state with H = 0 (solve for b, the larger root) and evaluate the whole Phat exactly.
bb = sp.symbols("bb")
st = {x: sp.Rational(1, 3), y: sp.Rational(-2, 5), uu: sp.Rational(3, 7)}
roots = sp.solve(sp.Eq((2 * E**2 - b * S).subs(st).subs(b, bb), 0), bb)
for root in roots:
    v = sp.simplify(val.subs({dFG: 0, dGG: 0, aFFF: 0}).subs(st).subs(b, root))
    print("H = 0 root b =", root, ":  Phat =", v)
