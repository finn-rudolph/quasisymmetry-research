"""M40 x1: symbolic check (sympy, exact) of Lemma 1 of theorem.md: the velocity of the odd part (P, u11) of the second
jet along the field line through an axis-type point with second jet of symmetric type.

A general polynomial pair (chi, u) with chi of degree 3 and u of degree 2 in normal form,
    Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]],   grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]],   B(0) = u(0) = e_z,
subject to the equations of level <= 3 (div u = 0 and [u, B] = 0 through degree 1, u.B = 1 through degree 2).
Along the field line Gamma of B through 0 (arclength l, Frenet frame t, n, b):
    P(l) = -n.(Hess chi) n / |B|,     s1(l) = n.S n,     S = sym grad u.
Claim (second jet of symmetric type P = u11 = 0, T = -h, u12 = h - g/2, u21 = 2s - h + g/2; q = d_xx u_z(0)):
    dP/dl (0) = q + 4 h s,       ds1/dl (0) = -q + (g - 4h) s,       d_xz u_x(0) = -q - 2 h s,
    kappa(0) = 1, kappa'(0) = 0, |B|'(0) = 0, tau(0) = g/2 - h.
Also for the GENERAL axis-type second jet: d(P + s1)/dl = -2 s2 (T - tau) + ... is not needed and not checked here.
"""
import sympy as sp
x, y, z = sp.symbols('x y z')
X = (x, y, z)
h, g, s = sp.symbols('h g s')
P, u11 = 0, 0
T, u12, u21 = -h, h - g / 2, 2 * s - h + g / 2
H = sp.Matrix([[-P, -T, 1], [-T, P, 0], [1, 0, 0]])
U = sp.Matrix([[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]])
mons3 = [x**a * y**b * z**(3 - a - b) for a in range(4) for b in range(4 - a)]
mons2 = [x**a * y**b * z**(2 - a - b) for a in range(3) for b in range(3 - a)]
c3 = sp.symbols('c0:%d' % len(mons3))
w = [sp.symbols('w%d_0:%d' % (i, len(mons2))) for i in range(3)]
xv = sp.Matrix(X)
chi = z + (xv.T * H * xv)[0] / 2 + sum(c * m for c, m in zip(c3, mons3))
u = [sp.Matrix([0, 0, 1])[i] + (U * xv)[i] + sum(c * m for c, m in zip(w[i], mons2)) for i in range(3)]
B = [sp.diff(chi, v) for v in X]
eqs = []


def coeffs_upto(expr, d):
    pol = sp.Poly(sp.expand(expr), x, y, z)
    return [c for (i, j, k), c in pol.terms() if i + j + k <= d]


eqs += coeffs_upto(sum(sp.diff(B[i], X[i]) for i in range(3)), 1)                      # chi harmonic (degree 3 part)
eqs += coeffs_upto(sum(sp.diff(u[i], X[i]) for i in range(3)), 1)                      # div u
for i in range(3):
    br = sum(u[j] * sp.diff(B[i], X[j]) - B[j] * sp.diff(u[i], X[j]) for j in range(3))
    eqs += coeffs_upto(br, 1)
eqs += coeffs_upto(sum(u[i] * B[i] for i in range(3)) - 1, 2)
unk = list(c3) + [c for row in w for c in row]
sol = sp.solve(eqs, unk, dict=True)
assert len(sol) == 1, 'the equations of level <= 3 are inconsistent or not affine'
sol = sol[0]
free = [v for v in unk if v not in sol]
print('level <= 3 equations: %d, unknowns %d, free %d' % (len(eqs), len(unk), len(free)))
chi = chi.subs(sol); u = [c.subs(sol) for c in u]
B = sp.Matrix([sp.diff(chi, v) for v in X])
Bn = sp.sqrt((B.T * B)[0])
t = B / Bn


def along(vec_or_scalar):            # derivative along the unit tangent
    if isinstance(vec_or_scalar, sp.MatrixBase):
        return sp.Matrix([sum(t[j] * sp.diff(c, X[j]) for j in range(3)) for c in vec_or_scalar])
    return sum(t[j] * sp.diff(vec_or_scalar, X[j]) for j in range(3))


kvec = along(t)
kap = sp.sqrt((kvec.T * kvec)[0])
n = kvec / kap
bvec = t.cross(n)
Hs = sp.Matrix(3, 3, lambda i, j: sp.diff(chi, X[i], X[j]))
gu = sp.Matrix(3, 3, lambda i, j: sp.diff(u[i], X[j]))
S = (gu + gu.T) / 2
Pf = -(n.T * Hs * n)[0] / Bn
s1f = (n.T * S * n)[0]
tauf = -(along(bvec).T * n)[0]
at0 = {x: 0, y: 0, z: 0}
ev = lambda e: sp.simplify(e.subs(at0))
q = sp.diff(u[2], x, 2).subs(at0)
dxz = sp.diff(u[0], x, z).subs(at0)
checks = [
    ('kappa(0) = 1', ev(kap) - 1),
    ('n(0) = e_x', sp.simplify((n.subs(at0) - sp.Matrix([1, 0, 0])).norm())),
    ('P(0) = 0', ev(Pf)),
    ('s1(0) = 0', ev(s1f)),
    ('tau(0) = g/2 - h', ev(tauf) - (g / 2 - h)),
    ("|B|'(0) = 0", ev(along(Bn))),
    ("kappa'(0) = 0", ev(along(kap))),
    ('d_xz u_x(0) = -q - 2hs', sp.simplify(dxz + q + 2 * h * s)),
    ("s1'(0) = -q + (g - 4h) s", sp.simplify(ev(along(s1f)) - (-q + (g - 4 * h) * s))),
    ("P'(0) = q + 4hs", sp.simplify(ev(along(Pf)) - (q + 4 * h * s))),
]
ok = True
for name, val in checks:
    good = sp.simplify(val) == 0
    ok &= good
    print('%-28s %s' % (name, 'OK' if good else 'FAILS: ' + str(val)))
print('q =', sp.simplify(q), ' (free level-3 data:', free, ')')
print('ALL OK' if ok else 'SOME CHECK FAILS')
