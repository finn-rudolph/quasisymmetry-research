"""M26 check c06.

(1) Proposition (chi-only reduction of jets), on explicit data.  Start from the exact axisymmetric vacuum solution
    chi = I0 phi + f(R,z), u = R e_phi / I0  (f a harmonic polynomial), expand at a point with W != 0, truncate at
    stage L = 6, and perturb the top level by elements of the level-L symbol kernel:
        chi_L += eps1 * g,  g harmonic of degree L and constant along u0     (u_(L-1) unchanged),
        u_(L-1) += eps2 * B0 x grad(psi),  psi of degree L, constant along B0 (chi unchanged).
    The result is a stage-L jet that is NOT the truncation of a solution.  The proposition predicts
        [T]_d = [D]_d = 0 for d <= L-4,   [u - grad F x grad G / W]_d = 0 for d <= L-3,
    and the script also reports that [T]_(L-3) and [u - u^chi]_(L-2) are not zero (the orders are sharp).
(2) The axisymmetric fields d phi + f(R,z), f odd in z: on the symmetry line (z = 0) grad G = 0 iff
        2 q^2 q'' = -2 d^2 q'/R^3 + 4 q q'^2 - 2 q^2 q'/R,   q(R) = f_z(R,0).
"""
import sys
import sympy as sp

ok_all = True


def report(name, good):
    global ok_all
    ok_all &= bool(good)
    print(('PASS' if good else 'FAIL'), name)


X, Y, Z = V = sp.symbols('X Y Z', real=True)


def trunc(e, d):
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    p = sp.Poly(e, *V)
    return sp.Add(*[c * X**m[0] * Y**m[1] * Z**m[2] for m, c in p.terms() if sum(m) <= d])


def hpart(e, d):
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    p = sp.Poly(e, *V)
    return sp.Add(*[c * X**m[0] * Y**m[1] * Z**m[2] for m, c in p.terms() if sum(m) == d])


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in V])


def dd(v, f):
    return sum(v[i] * sp.diff(f, V[i]) for i in range(3))


def taylor(expr, x, y, z, p0, L):
    """Taylor polynomial of degree L at p0 in the shifted variables (X,Y,Z)"""
    t = sp.Symbol('t')
    e = expr.subs({x: p0[0] + t * X, y: p0[1] + t * Y, z: p0[2] + t * Z}, simultaneous=True)
    ser = sp.series(e, t, 0, L + 1).removeO()
    return sp.expand(ser.subs(t, 1))


# ---------------- (1)
L = 6
x, y, z = sp.symbols('x y z', real=True)
I0 = sp.Integer(2)
R2 = x**2 + y**2
# harmonic axisymmetric polynomial, no symmetry in z, so that W != 0 at the base point
f = sp.Rational(1, 3) * z + sp.Rational(1, 5) * (2 * z**2 - R2) + sp.Rational(1, 7) * (2 * z**3 - 3 * z * R2)
assert sp.simplify(sum(sp.diff(f, v, 2) for v in (x, y, z))) == 0
p0 = (sp.Integer(1), sp.Integer(0), sp.Rational(1, 2))
# phi = atan2(y,x): Taylor at (1,0): use atan(y/x)
chi_exact = I0 * sp.atan(y / x) + f
chiT = taylor(chi_exact, x, y, z, p0, L)
chiT = chiT - chiT.subs({X: 0, Y: 0, Z: 0})
uT = sp.Matrix([-(p0[1] + Y), p0[0] + X, 0]) / I0          # exact (affine)
report('truncated chi is harmonic', sp.expand(sum(sp.diff(chiT, v, 2) for v in V)) == 0)
B0 = grad(chiT).subs({X: 0, Y: 0, Z: 0})
u0 = uT.subs({X: 0, Y: 0, Z: 0})
# kernel element of type "B": harmonic, degree L, constant along u0
e1 = sp.Matrix([0, 0, 1])                       # u0 is along e_y here: (0, 1/2, 0)
assert u0[0] == 0 and u0[2] == 0
gker = sp.re(sp.expand((X + sp.I * Z)**L))      # harmonic in (X,Z), independent of Y
# stream element: u = B0 x grad(psi), psi of degree L constant along B0
n1 = sp.Matrix([1, 0, 0])                        # a vector orthogonal to B0?
ell = (B0.cross(sp.Matrix([1, 0, 0]))).T * sp.Matrix(V)     # linear form vanishing on B0
ell = sp.expand(ell[0])
psi = ell**L + (sp.Matrix(V).dot(B0.cross(B0.cross(sp.Matrix([1, 0, 0])))))**L
assert sp.expand(dd(B0, psi)) == 0
eps1, eps2 = sp.Rational(3, 7), sp.Rational(-2, 5)
chiJ = sp.expand(chiT + eps1 * gker)
uJ = sp.Matrix([sp.expand(c) for c in (uT + eps2 * B0.cross(grad(psi)))])
Bj = grad(chiJ)


def jet_residuals(chi, u, L):
    B = grad(chi)
    res = []
    bk = sp.Matrix([dd(u, B[i]) - dd(B, u[i]) for i in range(3)])
    for d_ in range(0, L - 1):
        res += [hpart(c, d_) for c in bk] + [hpart(sum(sp.diff(u[i], V[i]) for i in range(3)), d_)]
    for d_ in range(0, L):
        res.append(hpart(u.dot(B) - 1, d_))
    return res


report('the perturbed pair is a stage-%d jet (all equations of level <= %d hold)' % (L, L),
       all(r == 0 for r in jet_residuals(chiJ, uJ, L)) and sp.expand(sum(sp.diff(chiJ, v, 2) for v in V)) == 0)
report('it is not the truncation of the exact solution, and the unperturbed truncation is a jet too',
       all(r == 0 for r in jet_residuals(chiT, uT, L)) and sp.expand(chiJ - chiT) != 0)

M = L - 2                      # work modulo degree > M
F = trunc(Bj.dot(Bj), M + 2)
G = trunc(dd(Bj, F), M + 1)
H = trunc(dd(Bj, G), M)
gF = sp.Matrix([trunc(c, M) for c in grad(F)])
gG = sp.Matrix([trunc(c, M) for c in grad(G)])
gH = sp.Matrix([trunc(c, M - 1) for c in grad(H)])
n = sp.Matrix([trunc(c, M) for c in gF.cross(gG)])
W = trunc(n.dot(Bj), M)
T = trunc(n.dot(gH), M - 1)
D = trunc(n.dot(grad(W)), M - 1)
W0 = W.subs({X: 0, Y: 0, Z: 0})
report('W(0) != 0 at the base point (W(0) = %s)' % W0, W0 != 0)
report('[T]_d = 0 for d <= L-4', all(hpart(T, d_) == 0 for d_ in range(0, L - 3)))
report('[D]_d = 0 for d <= L-4', all(hpart(D, d_) == 0 for d_ in range(0, L - 3)))
# u - n/W  <=>  W u - n  (W(0) != 0): orders agree
Rv = sp.Matrix([trunc(W * c, M) for c in uJ]) - n
report('[W u - grad F x grad G]_d = 0 for d <= L-3', all(hpart(c, d_) == 0 for c in Rv for d_ in range(0, L - 2)))
print('   sharpness: [T]_(L-3) != 0: %s;  [W u - n]_(L-2) != 0: %s'
      % (hpart(T, L - 3) != 0, any(hpart(c, L - 2) != 0 for c in Rv)))

# ---------------- (2)
Rr, zz, d = sp.symbols('R z d', positive=True)
q = sp.Function('q')(Rr)
f3 = -(sp.diff(q, Rr, 2) + sp.diff(q, Rr) / Rr) / 6             # harmonicity at order z
fz = q * zz + f3 * zz**3
lap = sp.diff(fz, Rr, 2) + sp.diff(fz, Rr) / Rr + sp.diff(fz, zz, 2)
report('(2) f = q z + f3 z^3 is harmonic to first order in z', sp.simplify(sp.diff(lap, zz).subs(zz, 0)) == 0 and sp.simplify(lap.subs(zz, 0)) == 0)
BR, Bz = sp.diff(fz, Rr), sp.diff(fz, zz)
Fc = BR**2 + d**2 / Rr**2 + Bz**2
Gc = BR * sp.diff(Fc, Rr) + Bz * sp.diff(Fc, zz)
dzG = sp.simplify(sp.diff(Gc, zz).subs(zz, 0))
claim = -2 * d**2 * sp.diff(q, Rr) / Rr**3 + 4 * q * sp.diff(q, Rr)**2 - 2 * q**2 * sp.diff(q, Rr, 2) - 2 * q**2 * sp.diff(q, Rr) / Rr
report('(2) d_z G on z = 0 equals -2d^2 q\'/R^3 + 4 q q\'^2 - 2 q^2 q\'\' - 2 q^2 q\'/R', sp.simplify(dzG - claim) == 0)
report('(2) q = const (helicoid field) solves it; G = 0 on z = 0', sp.simplify(claim.subs(q, sp.Symbol('c')).doit()) == 0 and sp.simplify(Gc.subs(zz, 0)) == 0)

print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
