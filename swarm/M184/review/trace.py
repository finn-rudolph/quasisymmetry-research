"""Independent elimination of the frozen trace kernel, after the first-order rows.

In the (N,L,T) frame, both cubics are independent of T by the magnetic rows.
W_T = W_N = Z_T = 0.  The two free integration constants come from
div W = div Z = 0.  Test the last row as the divergence of M Z, with M frozen.
"""
import sympy as s


x, y, e, f, c, a, beta, d, g = s.symbols("x y e f c0 a beta d G_L")
transverse = s.Matrix([[a, beta], [d, -a]])
wl = e*x**3
zn = -beta*wl
zl = f*x**3 - s.integrate(s.diff(zn, x), (y, 0, y))
flux = transverse * s.Matrix([zn, zl])
divergence = s.diff(flux[0], x) + s.diff(flux[1], y)
row = s.expand(g*(s.diff(wl, x, 2) + s.diff(wl, y, 2)) + 2*c*s.diff(divergence, x))
block = s.Matrix([row.coeff(y), row.coeff(x)]).jacobian([e, f])
print("residual matrix, rows y,x and columns e,f:", block)
print("determinant:", s.factor(block.det()))
assert s.expand(block.det() - 144*c**2*beta**3) == 0
assert block.subs(beta, 0) == s.Matrix([[0, 0], [6*g, 0]])
print("beta=0: residual row 6 G_L e = 0")

# With rotational first jets, L is fixed and (DH)_L=c0 beta is constant
# around the circle. Thus (D^2 H)_L = (ML).grad(DH).
geometric_g = s.expand(transverse[:, 1].dot(c*transverse[0, :].T))
assert geometric_g == 0
print("rotational first jets: G_L =", geometric_g)
assert block.subs({beta: 0, g: geometric_g}) == s.zeros(2)
print("beta=0 with these jets: both e and f free")
