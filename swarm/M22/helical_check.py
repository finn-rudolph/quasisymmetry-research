"""M22 route 4: the helical rank-one family, exact symbolic check (sympy).
   chi = d*phi + c*Z,   u = alpha(R) d_phi + beta(R) d_Z,   alpha d + beta c = 1      (cylindrical R, phi, Z)
Checks: Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1; G = B.grad F = 0 identically (so W = 0);
stellarator symmetry about the X-axis; the strain on the line; and the second-jet relation
   a h^2 = k (r - h)        in X27's normal form (B0 = e_z, u0 = (0,a,1), b = |B0| = 1 after chi-scaling)
at the line point (R0, 0, 0).
Run: swarm/sw run M22 swarm/M22/helical_check.py"""
import sympy as sp

Y, Z, c, d = sp.symbols("Y Z c d", real=True)
X = sp.symbols("X", positive=True)
R = sp.sqrt(X**2 + Y**2)
al = sp.Function('alpha')
alpha = al(R)
beta = (1 - alpha * d) / c
chi = d * sp.atan(Y / X) + c * Z
V = (X, Y, Z)
B = [sp.simplify(sp.diff(chi, v)) for v in V]
u = [-alpha * Y, alpha * X, beta]
lap = sp.simplify(sum(sp.diff(chi, v, 2) for v in V))
divu = sp.simplify(sum(sp.diff(u[i], V[i]) for i in range(3)))
br = [sp.simplify(sum(u[j] * sp.diff(B[i], V[j]) - B[j] * sp.diff(u[i], V[j]) for j in range(3))) for i in range(3)]
uB = sp.simplify(sum(u[i] * B[i] for i in range(3)))
F = sp.simplify(sum(b * b for b in B))
G = sp.simplify(sum(B[i] * sp.diff(F, V[i]) for i in range(3)))
print('lap chi =', lap, '; div u =', divu, '; [u,B] =', br, '; u.B =', uB, '; F =', F, '; G =', G)
assert lap == 0 and divu == 0 and br == [0, 0, 0] and uB == 1 and G == 0
# parity under sigma (X,Y,Z) -> (X,-Y,-Z): chi odd, u anti-invariant
sub = {Y: -Y, Z: -Z}
assert sp.simplify(chi.subs(sub, simultaneous=True) + chi) == 0
us = [w.subs(sub, simultaneous=True) for w in u]
assert [sp.simplify(us[0] + u[0]), sp.simplify(us[1] - u[1]), sp.simplify(us[2] - u[2])] == [0, 0, 0]
# normal form at p = (R0,0,0)
R0 = sp.symbols('R0', positive=True)
at = {X: R0, Y: 0, Z: 0}
B0 = sp.Matrix([sp.simplify(b.subs(at)) for b in B])
bb = sp.sqrt(B0.dot(B0))
ex = sp.Matrix([1, 0, 0]); ez = B0 / bb; ey = ez.cross(ex)             # right-handed (ex, ey, ez)
H = sp.Matrix(3, 3, lambda i, j: sp.diff(chi, V[i], V[j])).subs(at)
Du = sp.Matrix(3, 3, lambda i, j: sp.diff(u[i], V[j])).subs(at).doit()
u0 = sp.Matrix([w.subs(at) for w in u])
# chi -> chi/b, u -> b u  (so that |B0| = 1)
h = sp.simplify((ex.T * H * ey)[0] / bb); k = sp.simplify((ex.T * H * ez)[0] / bb)
a = sp.simplify(u0.dot(ey) / u0.dot(ez))
r = sp.simplify(bb * (ex.T * Du * ey)[0]); t = sp.simplify(bb * (ey.T * Du * ex)[0])
print('a =', a); print('h =', h, '; k =', k); print('r =', r); print('t =', t)
rel = sp.simplify(a * h**2 - k * (r - h))
print('a h^2 - k (r - h) =', rel)
assert rel == 0
# other entries of the normal form
assert sp.simplify((ex.T * H * ex)[0]) == 0 and sp.simplify((ey.T * H * ey)[0]) == 0 and sp.simplify((ey.T * H * ez)[0]) == 0
s = sp.simplify((r + t) / 2)
print('line strain s = (r+t)/2 =', s, ' (zero iff alpha\' = 0, i.e. u Killing)')
print('ALL OK')
