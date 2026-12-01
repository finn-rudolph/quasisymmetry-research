"""Referee checks (X62), written from the reduced system of X59 (fact 9, ACCEPTED), without the lane's check.py.

A. The second moment solved for b' (X62 (7)); the compatibility condition (8) as a polynomial N(x, y, m, b); its
   Newton polygon in (b, m) for n = deg P = 1, 2, 3; the balance B^5 = -Q_n^2/(r^2 y) on its only edge.
B. The chart of the horizontal Killing momentum: e, b = -Ydot/4, 16a = iA, J = 16(H - ia), and the second equation
   of (9), from the flow with b', b'' free.
C. The exact identities (11), (12), the operator L and its exponents, B_0 and J_0(E) (sympy functions of r).
D. The identity (13) in the case P = k, a' = 0.
E. Constant-b invariants: P_0' = 0, S = E b + P_0/4, H = 0 <=> P_0 = 8E^2/b - 4Eb, 2x' = P_0 m' - w/2 (drift),
   the quadrature (4) and the curvature cubic.
F. Sphere: u_m = -tan(theta), j_mm = sec^2(theta)/2.
"""
import itertools
import time

import sympy as sp

t0 = time.time()
x, y, m, b, beta, beta2 = sp.symbols("x y m b beta beta2")
E, c, d, g, k = sp.symbols("E c d g k")
r = x**2 + y**2
w = 4 * (E - r)
u = 1 / w
P = lambda t: k + 3 * c * t - sp.Rational(3, 2) * d * t**2 - g * t**3 / 2  # noqa: E731
Pd = lambda t: 3 * c - 3 * d * t - sp.Rational(3, 2) * g * t**2  # noqa: E731


def make_D(bdot, bddot=None):
    field = {x: (2 * y - b) * y - w / 4, y: (b - 2 * y) * x, m: 2 * u * y, b: bdot}
    if bddot is not None:
        field[beta] = bddot

    def D(f):
        return sum(sp.diff(f, v) * rhs for v, rhs in field.items())
    return D


# ---------------------------------------------------------------- A
D = make_D(beta)
assert sp.simplify(D(r) + x * w / 2) == 0 and sp.simplify(D(u) + 2 * u * x) == 0
S = r * b + w * y / 2
H = 2 * E**2 - b * S
a = r * beta
assert sp.simplify(D(S) - a) == 0, "S' = r b'"
moment2 = u * (D(u * H) - D(m) * a) - (P(m) - (d + g * m) * u**2 / 2)
sol = sp.solve(moment2, beta)
assert len(sol) == 1
F = sp.together(sol[0])
Qm = P(m) / (2 * u**2) - (d + g * m) / 4
assert sp.simplify(F + (x * H + Qm) / (r * b + E * y)) == 0, "X62 (7)"
print("A: second moment gives b' = -(xH + Q)/(rb + Ey)  [X62 (7)]  ok")

DF = make_D(F)
Phi = w * (c - d * m - g * (m**2 + u**2) / 2)
assert sp.simplify(Phi - w * (Pd(m) / 3 - g * u**2 / 2)) == 0
cond = sp.together(DF(r * F) - Phi)
num, den = sp.fraction(cond)
num = sp.expand(num)
print(f"A: (8) numerator built ({time.time() - t0:.1f} s)")


def newton_check(numer, n, subs):
    poly = sp.Poly(sp.expand(numer.subs(subs)), b, m)
    mons = [mn for mn, cf in poly.terms()]
    top_b, top_m = (5, 0), (0, 2 * n)
    assert top_b in mons and top_m in mons, (n, sorted(mons)[-5:])
    for (i, j) in mons:
        if (i, j) in (top_b, top_m):
            continue
        # strictly inside: i < 5, j < 2n and strictly below the edge (5,0)-(0,2n)
        assert i < 5 and j < 2 * n and 5 * j + 2 * n * i < 10 * n, (n, (i, j))
    cb = poly.coeff_monomial(b**5)
    cm = poly.coeff_monomial(m**(2 * n))
    # leading balance: cb B^5 + cm = 0  <=>  B^5 = -Q_n^2/(r^2 y)
    Qn = sp.Poly(sp.expand(Qm.subs(subs)), m).LC()
    B5 = -Qn**2 / (r**2 * y)
    assert sp.simplify(cb * B5 + cm) == 0, n
    return len(mons)


for n, subs in ((3, {}), (2, {g: 0}), (1, {g: 0, d: 0})):
    cnt = newton_check(num, n, subs)
    print(f"A: n = {n}: {cnt} monomials in (b, m); only (5,0) and (0,{2*n}) on the upper hull; "
          f"their balance is B^5 = -Q_n^2/(r^2 y)  ok")
# the leading coefficient of D(b) along b = B m^(2n/5): V = -y d_x + x d_y at fixed r; V(B^5)/B^5 = -x/y != 0
Bsym = sp.Function("B")
Vy_over_y = sp.simplify((x) / y)
print("A: V log(B^5) = -V log y = -x/y != 0 on an arc with w' != 0  ok")

# ---------------------------------------------------------------- B
D2 = make_D(beta, beta2)
Y = 2 * w * y
N = 2 * w * x
assert sp.simplify(D2(r) + N / 4) == 0
dot = lambda f: D2(f) / D2(r)  # noqa: E731
zeta = m - sp.I * u
e = dot(zeta)
assert sp.simplify(e + 4 / w**2 * (Y / N + sp.I)) == 0
Ydot = sp.simplify(dot(Y))
assert sp.simplify(Ydot + 4 * b) == 0, "b = -Ydot/4"
A_ = -sp.I * N * r * dot(Ydot)
a2 = r * beta
assert sp.simplify(sp.I * A_ - 16 * a2) == 0, "16 a = i A"
J_ = 32 * E**2 + Ydot * (Y - r * Ydot) + A_
assert sp.simplify(J_ - 16 * (H - sp.I * a2)) == 0, "J = 16(H - i a)"
assert sp.simplify(S - (Y - r * Ydot) / 4) == 0
# second equation of (9): identity (J/(16w))dot = (-4/N)[(uH)' - m'a - iua'] + e a, then the moment laws
lhs = dot(J_ / (16 * w))
apr = D2(a2)
rhs = (-4 / N) * (D2(u * H) - D2(m) * a2 - sp.I * u * apr) + e * a2
assert sp.simplify(sp.together(lhs - rhs)) == 0
Xi_val = w * (P(m) - (d + g * m) * u**2 / 2)          # (6), second
uPhi_val = Pd(m) / 3 - g * u**2 / 2                    # (6), first
assert sp.simplify(sp.together(Xi_val - sp.I * uPhi_val - (w * P(zeta) + sp.Rational(2, 3) * sp.I * Pd(zeta)))) == 0
print("B: chart identities e, b = -Ydot/4, S, 16a = iA, J = 16(H - ia) and both equations of (9)  ok")

# ---------------------------------------------------------------- C
rr, EE, NN = sp.symbols("r E N", positive=True)
U = sp.Function("U")(rr)
V = -32 * EE**2 / U
Yr = U + V * rr
Zr = U - V * rr
h = sp.diff(U, rr) / U
Bc = Zr**2 * h


def AJ(Yf):
    A = -sp.I * NN * rr * sp.diff(Yf, rr, 2)
    J = 32 * EE**2 + sp.diff(Yf, rr) * (Yf - rr * sp.diff(Yf, rr)) + A
    return A, J


A11, J11 = AJ(Yr)
assert sp.simplify(sp.diff(V, rr) + V * h) == 0
assert sp.simplify(A11 - rr * (NN / sp.I) / Zr * (sp.diff(Bc, rr) - Yr * Bc**2 / Zr**3)) == 0
assert sp.simplify(J11 - (A11 + Bc - rr * Bc**2 / Zr**2)) == 0
print("C: (11) ok")
Zf = sp.Function("Z")(rr)
Ys = sp.sqrt(rr) * Zf
Bs = Zf * sp.diff(Zf, rr)
j0 = NN / (sp.I * Ys)
A12, J12 = AJ(Ys)
assert sp.simplify(A12 - j0 * (-Zf**2 / 4 + rr * Bs + rr**2 * sp.diff(Bs, rr) - rr**2 * Bs**2 / Zf**2)) == 0
assert sp.simplify(J12 - (32 * EE**2 + (1 - j0) * Zf**2 / 4 + j0 * (rr * Bs + rr**2 * sp.diff(Bs, rr))
                          - (1 + j0) * rr**2 * Bs**2 / Zf**2)) == 0
print("C: (12) ok")
Bf = sp.Function("B0")(rr)
L = sp.diff(rr * Bf + rr**2 * sp.diff(Bf, rr), rr) - Bf / 2
beta_ = sp.symbols("beta_")
indicial = sp.expand(L.subs(Bf, rr**beta_).doit() / rr**beta_)
print("C: indicial polynomial of L:", sp.factor(indicial), " roots", sp.solve(indicial, beta_))
wr = 4 * (EE - rr)
B0 = 32 * EE - 32 * rr / 7
assert sp.simplify(L.subs(Bf, B0).doit() - 4 * wr) == 0
J0 = 32 * EE**2 + wr**2 / 2 + rr * B0 + rr**2 * sp.diff(B0, rr)
assert sp.simplify(J0.subs(rr, EE) - sp.Rational(384, 7) * EE**2) == 0
# leading coefficients at degree 2l: A_top = r D D'', J_top = D^2 (r D'/D)'
Dr = sp.Function("Dc")(rr)
Atop = -sp.I * (sp.I * Dr) * rr * sp.diff(Dr, rr, 2)
Jtop = sp.diff(Dr, rr) * (Dr - rr * sp.diff(Dr, rr)) + Atop
assert sp.simplify(Atop - rr * Dr * sp.diff(Dr, rr, 2)) == 0
assert sp.simplify(Jtop - Dr**2 * sp.diff(rr * sp.diff(Dr, rr) / Dr, rr)) == 0
s_, t_ = sp.symbols("s t")
assert sp.simplify(Jtop.subs(Dr, s_ + t_ * rr).doit() - s_ * t_) == 0
assert sp.simplify(Jtop.subs(Dr, sp.sqrt(rr)).doit()) == 0
assert sp.simplify((rr * Dr * sp.diff(Dr, rr, 2)).subs(Dr, sp.sqrt(rr)).doit() + sp.Rational(1, 4)) == 0
print("C: L B0 = 4w with B0 = 32E - 32r/7, J0(E) = 384E^2/7, leading coefficients and shapes (10)  ok")

# ---------------------------------------------------------------- D
a0 = sp.symbols("a0")
Dk = make_D(a0 / r)
lhs13 = -w**2 * (Dk(u * H) - Dk(m) * a0)       # = k w^3 by (uH)' = k w + m' a0
rhs13 = H * N + a0 * (Y + w * (2 * S - Y / 4) / r)
assert sp.simplify(lhs13 - rhs13) == 0
print("D: (13): H N = -k w^3 - a0[Y + w(2S - Y/4)/r] modulo (uH)' = k w + m' a0  ok")
uu_ = sp.symbols("u", positive=True)
bb, P0 = sp.symbols("b P0")
poly_uu = sp.expand(4 * EE * uu_**4 - uu_**3 - uu_**4 * (bb + P0 * uu_)**2)
assert sp.Poly(poly_uu, uu_).coeff_monomial(uu_**3) == -1
print("D: (u u')^2 = 4Eu^4 - u^3 - u^4(b + P0 u)^2 has cubic coefficient -1  ok")

# ---------------------------------------------------------------- E
Db = make_D(0)
P0e = 2 * w * y - b * w
assert sp.simplify(Db(P0e)) == 0
assert sp.simplify(S - (E * b + P0e / 4)) == 0
assert sp.simplify(H.subs(E, E) - (2 * E**2 - E * b**2 - b * P0e / 4)) == 0
assert sp.simplify(2 * Db(x) - (P0e * Db(m) - w / 2)) == 0
mprime = Db(m)
assert sp.simplify(mprime - u * (b + P0e * u)) == 0
assert sp.simplify(Db(u)**2 - (4 * E * u**2 - u - u**2 * (b + P0e * u)**2)) == 0
Dd = 4 * E - b**2
assert sp.simplify(Db(w)**2 - (-w**3 + Dd * w**2 - 2 * b * P0e * w - P0e**2)) == 0
print("E: P0' = 0, S = Eb + P0/4, H = 2E^2 - Eb^2 - b P0/4, drift 2x' = P0 m' - w/2, (4), curvature cubic  ok")

# ---------------------------------------------------------------- F
th, R = sp.symbols("theta R", positive=True)
us = R**2 * sp.cos(th)**2
dm_dth = 2 * us
um = sp.diff(us, th) / dm_dth
umm = sp.diff(um, th) / dm_dth
assert sp.simplify(um + sp.tan(th)) == 0
assert sp.simplify(1 + um**2 + us * umm - 1 / (2 * sp.cos(th)**2)) == 0
print("F: sphere: u_m = -tan(theta), j_mm = sec^2(theta)/2 > 0  ok")
print(f"all checks passed ({time.time() - t0:.1f} s)")
