"""Exact algebra checks for X168's rotation arguments, independent of any field sample."""
import sys

import sympy as sp

x, y, c, k, R, q, a, d, H, theta = sp.symbols("x y c k R q a d H theta")
I = sp.I
z = x + I*y
zb = x - I*y
j = 7
beta = k-R
shear = a-d+I*(beta+q)
total = 0


def require(condition, name):
    global total
    if not condition:
        print("FAIL", name, flush=True)
        sys.exit(1)
    total += 1


def zero(expr, name):
    require(sp.expand(expr) == 0, name)


def lap(p):
    return sp.diff(p, x, 2) + sp.diff(p, y, 2)


def S(p):
    return a*sp.diff(p, x, 2) + (beta+q)*sp.diff(p, x, y) + d*sp.diff(p, y, 2)


def projection(p, size, h, r):
    # h = number of z derivatives, r = number of y derivatives.
    extra = size-h-r
    require(extra >= 0, "projection degree")
    # Coefficients of (X-iY)^h Y^r X^extra / (2^h i^r size!) on monomials.
    poly = sp.Poly(p, x, y)
    v = 0
    for t in range(h+1):
        i = size-r-t
        u = r+t
        v += (sp.binomial(h, t)*(-I)**t*sp.factorial(i)*sp.factorial(u)
              * poly.coeff_monomial(x**i*y**u))
    return sp.expand(v/(2**h*I**r*sp.factorial(size)))


def row(v, w):
    # The full part of (52) on v,w if u=z_field=0. Q_L=2 c R.
    return (H*lap(v)+2*c*R*lap(w)
            +2*c*sp.diff(a*sp.diff(v, x)+beta*sp.diff(w, x)
                        +q*sp.diff(v, y)+d*sp.diff(w, y), x)
            -6*c*S(v))


def strip_width(p, base, exe):
    # A zero remainder after removing base**exe tests the width bound exactly.
    return sp.rem(sp.expand(p), sp.expand(base**exe), x)


for t in range(5, 11):
    # The four columns of (52) after (55), at t=5 already independent.
    degree = t-2
    powers = [z**degree, zb**degree, x**degree, x**(degree-1)*y]
    columns = []
    for f in powers:
        p = sp.Poly(f, x, y)
        columns.append([p.coeff_monomial(x**(degree-i)*y**i) for i in range(4)])
    require(sp.Matrix(columns).det() != 0, "four independent columns")
print("ok  (52) harmonic + two real columns start at cubic output")

for n, h, r in [(3, 1, 2), (3, 2, 1), (4, 2, 2), (5, 3, 2), (5, 2, 3), (6, 3, 3),
                (8, 3, 3), (9, 4, 5), (10, 4, 5),
                (13, 4, 5), (14, 6, 6), (15, 7, 8), (16, 7, 8)]:
    zero(projection(z**n, n, h, r)-1, "positive normalization")
    for b in range(h):
        zero(projection(zb**(n-b)*z**b, n, h, r), "negative annihilation")
    for b in range(r):
        zero(projection(x**(n-b)*y**b, n, h, r), "real annihilation")
print("ok  all required annihilators and normalizations, including the short and long options")

for j in (6, 7):
    for sign in (1, -1):
        L = x + I*sign*y
        other = x-I*sign*y
        lam = a-d+I*sign*(beta+q)
        pure = L**j
        zero(row(pure, I*sign*pure)+4*c*lam*j*(j-1)*L**(j-2), "pure harmonic coefficient")
        # The coefficient of width two is found by leaving the two other factors alone.
        p = L**(j-2)*other**2
        vcol = row(p, I*sign*p)
        rhs = -4*c*lam*(j-2)*(j-3)*L**(j-4)*other**2
        zero(strip_width(vcol-rhs, L, j-3), "width two leading coefficient")
        if sign == -1:
            zero(projection(lam*(vcol-rhs), j-2, 2, j-4), "opposite column modulo shear^2")

    p = x**(j-3)*y**3
    wcol = row(sp.Integer(0), p)
    rhs = 2*c*k*(j-3)*(j-4)*x**(j-5)*y**3
    zero(strip_width(wcol-rhs, x, j-4), "width three leading coefficient")
    if j == 7:
        zero(projection(k*(wcol-rhs), 5, 2, 3), "real column modulo k^2")
print("ok  highest unwanted mixed terms in (52) have the extra shear or k factor")

# Leading lift from (55).
vh = j*z**(j-1)*zb/c
wh = I*vh+2*I*z**j/c
zero(sp.diff(vh, x)+sp.diff(wh, y), "lift divergence")
zero(c*lap(vh)-4*j*(j-1)*z**(j-2), "lift Laplacian")
zero(sp.diff(-k*x**j, x)+sp.diff(j*k*x**(j-1)*y, y), "stream divergence")
print("ok  the lift and the real stream satisfy their top equations")

# The first variation of the projected frame is skew in the transverse plane.
rx, ry, wx, wy, t = sp.symbols("rx ry wx wy t")
B = sp.Matrix([t*rx, t*ry, 1])
N = sp.Matrix([1, t*theta, t*wx])
L = sp.Matrix([-t*theta, 1, t*wy])
P = (N-t*wx*B)[:2, :]
Q = (L-t*wy*B)[:2, :]
metric = P*P.T+Q*Q.T
require(metric.subs(t, 0) == sp.eye(2), "constant metric")
require(metric.diff(t).subs(t, 0) == sp.zeros(2), "linear metric")
print("ok  transverse metric principal symbol has vanishing first variation")

# The corrected trace differentiates to zero on the two linear constraints.
aa, bb, cc, dd = sp.symbols("t111 t112 t122 t222")
Xlam = I*(aa-cc+2*I*bb)
Ylam = I*(bb-dd+2*I*cc)
radial = (aa+cc)-2*(aa-cc)
axial = (bb+dd)-2*(bb-dd)
zero(Xlam+I*Ylam - (I*(aa-3*cc)-(3*bb-dd)), "cubic Wirtinger components")
zero(radial+(aa-3*cc), "radial correction")
zero(axial+(3*bb-dd)-2*(bb+dd), "axial correction")
print("ok  corrected trace on the critical set")
print("PASS", total, "symbolic tests")
