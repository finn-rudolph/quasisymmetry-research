"""Referee of X46: M40's Lemma 1 with pressure (sympy, exact) -- the velocity v^p = (P'(0), s1'(0)) of the odd part of
the second jet along the field line through an axis-type point, for the pressure system (S) of M35 Sec. 0:
    curl B = -P(psi) u - l(psi) B,   u = (B + grad psi x B)/F,   div B = 0,   B.grad psi = 0,   Q = u.grad F = 0.
A general pair (B of degree 2, psi of degree 3) in normal form at 0 with second jet of symmetric type,
    B(0) = e_z,  grad B(0) = [[-P, -T + c0/2, 1], [-T - c0/2, P, 0], [1, 0, 0]]  (c0 = P0 + l0),
    psi = (a x^2 + 2 b x y + c y^2)/2 + cubic,   P = b = 0 (so u11 = b - P = 0),
subject to the equations of level <= 3 (curl and div through degree 1, B.grad psi through degree 2, Q through degree 1;
the profile slopes P1, l1 enter only at degree 2).  Along the field line of B through 0 (arclength l, Frenet frame):
    P(l) = -n.(sym grad B) n / |B|,     s1(l) = n.(sym grad u) n.
With (h, g, s) defined from the 2-jet by M40's dictionary T = -h, u12 = h - g/2, u21 = 2s - h + g/2 (u_ij = grad u(0)),
the script prints P'(0), s1'(0) and their sum, and compares with M40's vacuum Lemma 1 (P' + s1' = g s).
Vacuum control: P0 = l0 = 0 must give M40's Lemma 1 (with Q, the vacuum system E).
"""
import sys
import sympy as sp

x, y, z = sp.symbols('x y z')
X = (x, y, z)
T, a, c, P0, l0 = sp.symbols('T a c P0 l0')
vac = '--vac' in sys.argv
if vac:
    P0, l0 = sp.Integer(0), sp.Integer(0)
c0 = P0 + l0
Pq, bq = 0, 0                                   # symmetric type: P = 0, psi_xy = 0
G = sp.Matrix([[-Pq, -T + c0 / 2, 1], [-T - c0 / 2, Pq, 0], [1, 0, 0]])
xv = sp.Matrix(X)
mons2 = [x**i * y**j * z**(2 - i - j) for i in range(3) for j in range(3 - i)]
mons3 = [x**i * y**j * z**(3 - i - j) for i in range(4) for j in range(4 - i)]
bc = [sp.symbols('b%d_0:%d' % (i, len(mons2))) for i in range(3)]
pc = sp.symbols('p0:%d' % len(mons3))
B = sp.Matrix([sp.Matrix([0, 0, 1])[i] + (G * xv)[i] + sum(cc * m for cc, m in zip(bc[i], mons2)) for i in range(3)])
psi = (a * x**2 + 2 * bq * x * y + c * y**2) / 2 + sum(cc * m for cc, m in zip(pc, mons3))
gpsi = sp.Matrix([sp.diff(psi, v) for v in X])
F = (B.T * B)[0]


def trunc(expr, d):
    """the terms of the polynomial expr of total degree <= d"""
    pol = sp.Poly(sp.expand(expr), x, y, z)
    return sum(cf * x**i * y**j * z**k for (i, j, k), cf in pol.terms() if i + j + k <= d)


def inv_upto(Fp, d):
    """Taylor polynomial of 1/Fp through degree d, for a polynomial Fp with Fp(0) = 1"""
    E = sp.expand(Fp - 1)
    assert E.subs({x: 0, y: 0, z: 0}) == 0
    out, pw = sp.Integer(1), sp.Integer(1)
    for k in range(1, d + 1):
        pw = trunc(pw * E, d)
        out += (-1)**k * pw
    return trunc(out, d)


def coeffs_upto(expr, d):
    pol = sp.Poly(sp.expand(expr), x, y, z)
    return [cf for (i, j, k), cf in pol.terms() if i + j + k <= d]


# u through degree 2 (enough for every level <= 3 equation and for grad u along the line to first order)
Finv = inv_upto(F, 2)
u = sp.Matrix([trunc((B + gpsi.cross(B))[i] * Finv, 2) for i in range(3)])
curl = sp.Matrix([sp.diff(B[2], y) - sp.diff(B[1], z), sp.diff(B[0], z) - sp.diff(B[2], x),
                  sp.diff(B[1], x) - sp.diff(B[0], y)])
eqs = []
for i in range(3):
    eqs += coeffs_upto(curl[i] + P0 * u[i] + l0 * B[i], 1)
eqs += coeffs_upto(sum(sp.diff(B[i], X[i]) for i in range(3)), 1)
eqs += coeffs_upto((B.T * gpsi)[0], 2)
Fs = sp.expand(F)
eqs += coeffs_upto(sum(u[i] * sp.diff(Fs, X[i]) for i in range(3)), 1)
unk = [cc for row in bc for cc in row] + list(pc)
eqs = [e for e in eqs if e != 0]
sol = sp.solve(eqs, unk, dict=True)
assert len(sol) == 1, 'the equations of level <= 3 are inconsistent or not affine in the level-3 unknowns'
sol = sol[0]
free = [v for v in unk if v not in sol]
print('%s: level <= 3 equations %d, level-3 unknowns %d, free %d: %s'
      % ('VACUUM (P0 = l0 = 0)' if vac else 'pressure', len(eqs), len(unk), len(free), free))
B = B.subs(sol)
psi = psi.subs(sol)
u = u.subs(sol)
# check: the solved equations vanish identically
res = []
curl = sp.Matrix([sp.diff(B[2], y) - sp.diff(B[1], z), sp.diff(B[0], z) - sp.diff(B[2], x),
                  sp.diff(B[1], x) - sp.diff(B[0], y)])
for i in range(3):
    res += coeffs_upto(curl[i] + P0 * u[i] + l0 * B[i], 1)
res += coeffs_upto(sum(sp.diff(B[i], X[i]) for i in range(3)), 1)
gpsi = sp.Matrix([sp.diff(psi, v) for v in X])
res += coeffs_upto((B.T * gpsi)[0], 2)
assert all(sp.simplify(r) == 0 for r in res), 'solution check failed'

Bn = sp.sqrt((B.T * B)[0])
t = B / Bn


def along(e):
    if isinstance(e, sp.MatrixBase):
        return sp.Matrix([sum(t[j] * sp.diff(cc, X[j]) for j in range(3)) for cc in e])
    return sum(t[j] * sp.diff(e, X[j]) for j in range(3))


kvec = along(t)
kap = sp.sqrt((kvec.T * kvec)[0])
n = kvec / kap
gB = sp.Matrix(3, 3, lambda i, j: sp.diff(B[i], X[j]))
gu = sp.Matrix(3, 3, lambda i, j: sp.diff(u[i], X[j]))
SB = (gB + gB.T) / 2
S = (gu + gu.T) / 2
Pf = -(n.T * SB * n)[0] / Bn
s1f = (n.T * S * n)[0]
at0 = {x: 0, y: 0, z: 0}
ev = lambda e: sp.simplify(e.subs(at0))
gu0 = gu.subs(at0)
u12, u21 = gu0[0, 1], gu0[1, 0]
h = -T
g = 2 * (h - u12)
s = sp.simplify((u12 + u21 - 2 * 0) / 2 + 0)       # u21 = 2s - h + g/2  <=>  s = (u21 + h - g/2)/2
s = sp.simplify((u21 + h - g / 2) / 2)
q = sp.simplify(sp.diff(u[2], x, 2).subs(at0))
print('grad u(0) =', gu0.tolist())
print('dictionary: h = %s, g = %s, s = %s, q = d_xx u_z(0) = %s' % (h, sp.simplify(g), s, q))
print('kappa(0) = %s, n(0) = %s, P(0) = %s, s1(0) = %s, |B|\'(0) = %s, kappa\'(0) = %s'
      % (ev(kap), n.subs(at0).T.tolist(), ev(Pf), ev(s1f), ev(along(Bn)), ev(along(kap))))
dP = ev(along(Pf))
ds1 = ev(along(s1f))
print("P'(0)        =", sp.factor(dP))
print("s1'(0)       =", sp.factor(ds1))
print("P' + s1'     =", sp.factor(sp.simplify(dP + ds1)))
print("P' - (q + 4hs)        =", sp.factor(sp.simplify(dP - (q + 4 * h * s))))
print("s1' - (-q + (g-4h)s)  =", sp.factor(sp.simplify(ds1 - (-q + (g - 4 * h) * s))))
print("P' + s1' - g s        =", sp.factor(sp.simplify(dP + ds1 - g * s)))
# W := B.(grad F x grad G), G := B.grad F (M37, M40 Sec. 0: W(0) = -4 (T + u12) = 2 g in vacuum)
Fx = sp.expand((B.T * B)[0])
gF = sp.Matrix([sp.diff(Fx, v) for v in X])
Gx = (B.T * gF)[0]
gG = sp.Matrix([sp.diff(Gx, v) for v in X])
W0 = sp.simplify(((B.T * gF.cross(gG))[0]).subs(at0))
print('W(0)                  =', sp.factor(W0))
print('W(0) - 2 g            =', sp.factor(sp.simplify(W0 - 2 * g)))
print('W(0) - 2 (g + c0)     =', sp.factor(sp.simplify(W0 - 2 * (g + c0))))
print("P' + s1' - (W(0)/2) s =", sp.factor(sp.simplify(dP + ds1 - W0 / 2 * s)))
# the normalised witness v = c(psi) u, c'/c = l (M35 Sec. 0), c(psi_c) = 1, psi_c = 0: q_v := d_xx v_z(0)
cpsi = 1 + l0 * psi + sp.Symbol('l1') * psi**2          # only the linear term matters at degree 2 (psi = O(2))
qv = sp.simplify(sp.diff(trunc(cpsi * u[2], 2), x, 2).subs(at0))
g0 = W0 / 2
print('q_v = d_xx v_z(0)     =', sp.factor(qv), '   (q_v - q =', sp.factor(sp.simplify(qv - q)), ')')
chk = [("P'  - (q_v + 4 h s)", sp.simplify(dP - (qv + 4 * h * s))),
       ("s1' - (-q_v + (g0 - 4h) s), g0 = W(0)/2", sp.simplify(ds1 - (-qv + (g0 - 4 * h) * s))),
       ("P' + s1' - g0 s", sp.simplify(dP + ds1 - g0 * s))]
ok = True
for name, val in chk:
    ok &= (val == 0)
    print('%-42s %s' % (name, 'OK' if val == 0 else 'FAILS: %s' % sp.factor(val)))
print('LEMMA 1 IN VACUUM FORM: ' + ('ALL OK' if ok else 'FAILS'))
if not ok:
    sys.exit(3)
print('EXIT 0')
