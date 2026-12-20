"""M294 Task 2, ambient check. M278's circle-fibre jet at n = 0 (circle0.py's map X_1..X_4, with M278's constants)
tested by the PRIMARY equations in R^3, without the disk covector, the pairings or the terminal rows.

Circle of radius 1/k in the plane z = 0, Frenet frame at l = 0: T = e_y, N = -e_x, L = T x N = e_z.
Axisymmetric jet: X(u,v,l) = Rot_z(k l) Xhat(u,v), so d/dl acts on X and on B by k e_z x (.) at l = 0.
    W = X_l + omega X_theta (omega = j2 q, X_theta = u X_v - v X_u),  J = det(X_u, X_v, X_l),  B = W / J
(B is the push-forward of (d_l + omega d_theta)/J, hence divergence-free; checked).  Cartesian derivatives by
the inverse of DX = [X_u X_v X_l].  Tests (degrees in (u,v); X known through 4, so B is exact through 3):
  T1  J = S = (G + omega I)/b^2 through 3        T2  |B|^2 = b^2 through 3
  T3  B.X_l = G through 3                         T4  B.X_theta = I = I4 q^2 through 4
  T5  beta := B.(u X_u + v X_v)/q: degree 1 = 0, degree 2 = M278's beta_2
  T6  (curl B) x B = grad p = p_psi grad psi = O(5) through 2;  div B = 0 through 2.
Constants (M278 section 3.2, = circle_fibre.py): I2 = pp = pp2 = 0, beta_1 = 0,
    B2c = -j2 k^2 sigma, B2d = j2 (k^4 sigma^2 - k^4 + 1)/(2 k^2), I4 = j2 (k^4 sigma^2 + k^4 + 1)/(2 k^2).
Free: k, sigma, j2, b through 4, f_2, f_3, f_4.
"""
import contextlib
import io
import re
import sympy as sp

ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open("swarm/M278/circle0.py").read(), "circle0.py", "exec"), ns)
syms = {s: sp.Symbol(s) for s in ns["names"]}
k, sg, j2, I4 = syms["k"], syms["sg"], syms["j2"], syms["I4"]
u, v = syms["u"], syms["v"]
const = {syms[s]: 0 for s in ns["names"] if re.fullmatch(r"(B\w+|F\d)p+", s)}      # all l-derivatives zero
const.update({syms["I2"]: 0, syms["pp"]: 0, syms["pp2"]: 0, syms["B10"]: 0, syms["B01"]: 0,
              syms["B2c"]: -j2*k**2*sg, syms["B2d"]: j2*(k**4*sg**2 - k**4 + 1)/(2*k**2),
              syms["I4"]: j2*(k**4*sg**2 + k**4 + 1)/(2*k**2), syms["ki"]: 1/k})
X = {}
for m in range(1, 5):
    X[m] = [sp.expand(sp.sympify(str(f).replace("^", "**"), locals=syms).subs(const)) for f in ns["X"][m]]
for m in X:
    for f in X[m]:
        assert not (f.free_symbols & {syms[s] for s in ns["names"] if s.startswith("B")}), "X depends on beta?"
TOP = 4
q = u*u + v*v


def trunc(f, top):
    f = sp.expand(f)
    if f == 0:
        return f
    P = sp.Poly(f, u, v)
    return sum((c*u**a*v**b for (a, b), c in zip(P.monoms(), P.coeffs()) if a + b <= top), sp.Integer(0))


def part(f, d):
    f = sp.expand(f)
    if f == 0:
        return f
    P = sp.Poly(f, u, v)
    return sum((c*u**a*v**b for (a, b), c in zip(P.monoms(), P.coeffs()) if a + b == d), sp.Integer(0))


# Xhat in Cartesian: c0 + X^N N0 + X^L L0 + X^T T0, c0 = (1/k, 0, 0), N0 = (-1,0,0), L0 = (0,0,1), T0 = (0,1,0)
XN = sum(X[m][0] for m in X)
XL = sum(X[m][1] for m in X)
XT = sum(X[m][2] for m in X)
Xc = sp.Matrix([1/k - XN, XT, XL])
ez_cross = lambda V: sp.Matrix([-V[1], V[0], 0])
Xu = Xc.diff(u)
Xv = Xc.diff(v)
Xl = k*ez_cross(Xc)
Xth = sp.Matrix([sp.expand(u*Xv[i] - v*Xu[i]) for i in range(3)])
om = j2*q
W = sp.Matrix([trunc(Xl[i] + om*Xth[i], TOP) for i in range(3)])
DX = sp.Matrix.hstack(Xu, Xv, Xl).applyfunc(lambda f: trunc(f, TOP))
J = trunc(DX.det(), TOP - 1)          # exact through degree 3 (X_u, X_v known through 3)
# 1/J through 3
J0 = part(J, 0)
assert sp.simplify(J0 - 1) == 0
dJ = J - 1
invJ = trunc(1 - dJ + dJ**2 - dJ**3, 3)
B = sp.Matrix([trunc(W[i]*invJ, 3) for i in range(3)])
# strength b, profiles
bco = {m: [syms[f"{pre}{m-i}{i}"] for i in range(m + 1)] for m, pre in zip(range(2, 5), "bce")}
b = 1 + u + sum((c*u**(m - i)*v**i for m in bco for i, c in enumerate(bco[m])), sp.Integer(0))
Hq = 1                                # H = G + omega I = 1 + (2 j2 I2 - pp2) q^2/4 + ... = 1 + O(6) here
Sb = trunc(Hq*sum(((-1)**j*(j + 1)*(b - 1)**j for j in range(5)), sp.Integer(0)), 4)
Iq = (j2*(k**4*sg**2 + k**4 + 1)/(2*k**2))*q**2
G = trunc(Hq - om*Iq, 4)
ok = True


def report(name, expr, top):
    global ok
    bad = [d for d in range(top + 1) if sp.simplify(part(expr, d)) != 0]
    ok &= not bad
    print(f"{name}: {'zero through degree ' + str(top) if not bad else 'NONZERO at degrees ' + str(bad)}")


report("T1 J - S", J - Sb, 3)
report("T2 |B|^2 - b^2", trunc(B.dot(B), 3) - trunc(b*b, 3), 3)
report("T3 B.X_l - G", trunc(B.dot(Xl), 3) - G, 3)
report("T4 B.X_theta - I", trunc(B.dot(Xth), 4) - Iq, 4)
Xe = sp.Matrix([sp.expand(u*Xu[i] + v*Xv[i]) for i in range(3)])
BE = trunc(B.dot(Xe), 4)
beta1 = sp.expand(part(BE, 3)/q)
beta2 = sp.factor(part(BE, 4))
print("T5 beta_1 = [B.(u X_u + v X_v)]_3 / q =", sp.simplify(beta1))
B2 = sp.expand(sp.cancel(part(BE, 4)/q))
P2 = sp.Poly(B2, u, v)
c_uu, c_uv, c_vv = (P2.coeff_monomial(u**2), P2.coeff_monomial(u*v), P2.coeff_monomial(v**2))
B2c_amb, B2d_amb, B2m_amb = sp.simplify((c_uu - c_vv)/2), sp.simplify(c_uv/2), sp.simplify((c_uu + c_vv)/2)
print("   beta_2: B2c =", sp.factor(B2c_amb), "; B2d =", sp.factor(B2d_amb), "; mean B2m =", sp.factor(B2m_amb))
dB2 = [sp.simplify(B2c_amb + j2*k**2*sg), sp.simplify(B2d_amb - j2*(k**4*sg**2 - k**4 + 1)/(2*k**2))]
print("   minus M278's B2c, B2d:", dB2)
ok &= sp.simplify(beta1) == 0 and dB2 == [0, 0]
# Cartesian derivatives: grad_x f = DX^{-T} (f_u, f_v, f_l); DX^{-1} through degree 2
DX0 = DX.applyfunc(lambda f: part(f, 0))
A0inv = DX0.inv()
E = (DX - DX0).applyfunc(lambda f: trunc(f, 2))
M = A0inv*E
Minv = (sp.eye(3) - M + M*M).applyfunc(lambda f: trunc(f, 2))
DXinv = (Minv*A0inv).applyfunc(lambda f: trunc(f, 2))
assert all(sp.simplify(e) == 0 for e in (DXinv*DX - sp.eye(3)).applyfunc(lambda f: trunc(f, 2)))
dB = sp.Matrix(3, 3, lambda i, a: [B[i].diff(u), B[i].diff(v), k*ez_cross(B)[i]][a])   # dB_i / d xi_a
gradB = (dB*DXinv).applyfunc(lambda f: trunc(f, 2))                                     # dB_i / dx_j
divB = trunc(gradB.trace(), 2)
curl = sp.Matrix([gradB[2, 1] - gradB[1, 2], gradB[0, 2] - gradB[2, 0], gradB[1, 0] - gradB[0, 1]])
force = curl.cross(B).applyfunc(lambda f: trunc(f, 2))
report("T6 div B", divB, 2)
for i in range(3):
    report(f"T6 [(curl B) x B]_{'xyz'[i]}", force[i], 2)
print("PASS amb0" if ok else "FAIL amb0")
if not ok:
    raise SystemExit(3)
