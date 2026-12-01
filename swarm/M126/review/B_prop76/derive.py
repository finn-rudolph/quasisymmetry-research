"""Independent derivation of the linearised system at chi_0 = phi + f(R,z), u_0 = d_phi (cylindrical coords).

1. Linearise  Lap chi = 0, div u = 0, [u, grad chi] = 0, u . grad chi = 1  around (chi_0, u_0) in the mode e^{i n phi},
   directly from the nonlinear expressions (derivative in eps at eps = 0), metric dR^2 + R^2 dphi^2 + dz^2.
2. Put Xi = -u_1/(i n) and compare with the lane's component system (Xi) (result.md l. 1271-1272).
3. Check that the Laplace equation is implied (div [Xi,B0] = Xi(div B0) - B0(div Xi)).
4. Form of f: general axisymmetric harmonic f with f = O(3) at (x,z) = (0,0), up to degree 4.
5. Rigid motions (modes +-1 of d_x and of the rotation about the x axis) solve (Xi) for arbitrary f(R,z).
"""
import sympy as sp

R, ph, z, eps = sp.symbols('R phi z epsilon', real=True)
n = sp.symbols('n', nonzero=True)
I = sp.I
f = sp.Function('f')(R, z)
X = sp.Function('X')(R, z)
U, V, W = [sp.Function(s)(R, z) for s in ('U', 'V', 'W')]
coords = (R, ph, z)
g = sp.diag(1, R**2, 1)
ginv = g.inv()
e = sp.exp(I * n * ph)


def grad(s):
    return [sum(ginv[i, j] * sp.diff(s, coords[j]) for j in range(3)) for i in range(3)]


def div(Y):
    return sum(sp.diff(R * Y[i], coords[i]) for i in range(3)) / R


def bracket(Y, Zv):
    return [sum(Y[j] * sp.diff(Zv[k], coords[j]) - Zv[j] * sp.diff(Y[k], coords[j]) for j in range(3)) for k in range(3)]


def dot(Y, Zv):
    return sum(g[i, j] * Y[i] * Zv[j] for i in range(3) for j in range(3))


chi = ph + f + eps * X * e
u = [eps * U * e, 1 + eps * V * e, eps * W * e]
B = grad(chi)
conds = {
    'lap': div(B),
    'divu': div(u),
    'brR': bracket(u, B)[0], 'brphi': bracket(u, B)[1], 'brz': bracket(u, B)[2],
    'dot': dot(u, B) - 1,
}
lin = {}
for k, c in conds.items():
    c0 = sp.simplify(c.subs(eps, 0))
    assert k == 'lap' or c0 == 0, (k, c0)
    lin[k] = sp.simplify(sp.expand(sp.diff(c, eps).subs(eps, 0) / e))
    print(f'linearised {k}: {lin[k]}  = 0')
print('order 0: lap ->', sp.simplify(conds['lap'].subs(eps, 0)), '(= Lap f)')

# Xi = -u_1/(i n): U = -i n A, V = -i n P, W = -i n Z; X from the dot condition
A, P, Z = [sp.Function(s)(R, z) for s in ('A', 'P', 'Z')]
sub = {U: -I * n * A, V: -I * n * P, W: -I * n * Z}
Xsol = sp.solve(lin['dot'].subs(sub), X)[0]
print('X from dot condition:', sp.simplify(Xsol), ' (Xi . B0 = A f_R + P + Z f_z)')
assert sp.simplify(Xsol - (A * sp.diff(f, R) + P + Z * sp.diff(f, z))) == 0

mine = {k: sp.expand(sp.simplify(lin[k].subs(sub).subs(X, Xsol).doit())) for k in ('divu', 'brR', 'brphi', 'brz')}

# lane's (Xi), with x = R - 1 (d_x = d_R)
fR, fz = sp.diff(f, R), sp.diff(f, z)
Ax, Az, Px, Pz, Zx, Zz = sp.diff(A, R), sp.diff(A, z), sp.diff(P, R), sp.diff(P, z), sp.diff(Z, R), sp.diff(Z, z)
lane = {
    'E1': R**3 * (fR * Px + fz * Pz) + 2 * I * n * R * P + 2 * A + I * n * R * (A * fR + Z * fz),
    'E2': A + R * Ax + I * n * R * P + R * Zz,
    'E3': R**2 * (2 * fR * Ax + fz * Az + fz * Zx) + I * n * A + R**2 * Px,
    'E4': R**2 * (fR * Zx + 2 * fz * Zz + fR * Az) + I * n * Z + R**2 * Pz,
}
pairs = {'brphi': 'E1', 'divu': 'E2', 'brR': 'E3', 'brz': 'E4'}
for k, L in pairs.items():
    ratio = sp.simplify(mine[k] / lane[L])
    print(f'mine[{k}] / lane[{L}] = {ratio}')
    assert ratio.free_symbols <= {R, n}, 'ratio is not a function of R, n alone'
    assert not ratio.has(sp.Derivative) and not ratio.atoms(sp.core.function.AppliedUndef)

# 3. Laplace implied: Lap(Xi.B0 e) == Xi(div B0) - B0(div Xi) - div(Res), Res = [Xi,B0] - grad(Xi.B0)
Xi = [A * e, P * e, Z * e]
B0 = grad(ph + f)
s = dot(Xi, B0)
Res = [a - b for a, b in zip(bracket(Xi, B0), grad(s))]
lhs = div(grad(s))
divB0 = div(B0)
divXi = div(Xi)
rhs = sum(Xi[j] * sp.diff(divB0, coords[j]) for j in range(3)) - sum(B0[j] * sp.diff(divXi, coords[j]) for j in range(3)) - div(Res)
print('Laplace identity residual:', sp.simplify(sp.expand(lhs - rhs)))

# 4. form of f
x, zz = sp.symbols('x z')
al, be, ga, de = sp.symbols('alpha beta gamma delta')
cs = sp.symbols('k0:9')
f3 = cs[0] * x**3 + cs[1] * x**2 * zz + cs[2] * x * zz**2 + cs[3] * zz**3
f4 = cs[4] * x**4 + cs[5] * x**3 * zz + cs[6] * x**2 * zz**2 + cs[7] * x * zz**3 + cs[8] * zz**4
F = f3 + f4
eq = sp.expand((1 + x) * (sp.diff(F, x, 2) + sp.diff(F, zz, 2)) + sp.diff(F, x))
eqs = [c for (i, j), c in sp.Poly(eq, x, zz).terms() if i + j <= 2]
sol = sp.solve(eqs, cs, dict=True)
print('general f (deg 3,4):', sp.factor_terms(sp.expand(F.subs(sol[0]))), '; free:', [c for c in cs if c not in sol[0]])
flane = (al * (x**3 - 3 * x * zz**2) + be * (3 * x**2 * zz - zz**3) - sp.Rational(3, 2) * al * x**2 * zz**2 - be * x * zz**3
         + sp.Rational(1, 2) * al * zz**4 + ga * (x**4 - 6 * x**2 * zz**2 + zz**4) + de * (4 * x**3 * zz - 4 * x * zz**3))
eqL = sp.expand((1 + x) * (sp.diff(flane, x, 2) + sp.diff(flane, zz, 2)) + sp.diff(flane, x))
low = [c for (i, j), c in sp.Poly(eqL, x, zz).terms() if i + j <= 2]
print('lane f: residual of the Laplace eq. in degrees <= 2:', low)
# the lane's family is the whole solution space: match coefficients
Fg = sp.expand(F.subs(sol[0]))
free = [c for c in cs if c not in sol[0]]
mt = sp.solve([c for c in sp.Poly(sp.expand(Fg - flane), x, zz).coeffs()], free, dict=True)
print('general solution = lane family with', mt)

# 5. rigid motions, arbitrary f(R,z): modes of d_x and of the rotation about the x axis
for nn, (a_, p_, z_), name in [(1, (sp.Rational(1, 2), I / (2 * R), 0), 'd_x, n=1'),
                                (-1, (sp.Rational(1, 2), -I / (2 * R), 0), 'd_x, n=-1'),
                                (1, (I * z / 2, -z / (2 * R), -I * R / 2), 'rot x-axis, n=1'),
                                (-1, (-I * z / 2, -z / (2 * R), I * R / 2), 'rot x-axis, n=-1')]:
    res = [sp.simplify(lane[k].subs(n, nn).subs({A: a_, P: p_, Z: z_}).doit()) for k in ('E1', 'E2', 'E3', 'E4')]
    print('rigid motion', name, '-> (Xi) residuals', res)
# the modes are those of the real Killing fields: check d_x and y d_z - z d_y in cylindrical components
xc, yc = R * sp.cos(ph), R * sp.sin(ph)
# d_x = cos(phi) d_R - sin(phi)/R d_phi ;  y d_z - z d_y = -z sin(phi) d_R - z cos(phi)/R d_phi + R sin(phi) d_z
for name, comp, (a_, p_, z_) in [('d_x', (sp.cos(ph), -sp.sin(ph) / R, 0), (sp.Rational(1, 2), I / (2 * R), 0)),
                                  ('y d_z - z d_y', (-z * sp.sin(ph), -z * sp.cos(ph) / R, R * sp.sin(ph)),
                                   (I * z / 2, -z / (2 * R), -I * R / 2))]:
    rec = [sp.simplify(sp.expand((c_ * sp.exp(I * ph) + sp.conjugate(c_) * sp.exp(-I * ph)).rewrite(sp.cos)) - comp[k])
           for k, c_ in enumerate((a_, p_, z_))]
    print('mode +1 part of', name, 'reproduces the field:', rec)
