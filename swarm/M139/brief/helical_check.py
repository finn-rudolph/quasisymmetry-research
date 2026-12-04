"""Brief writer's check (M139/X80): an exact Killing example of the statement's hypotheses on a flat, non-Euclidean
tube, compared with the project's engine (M126's referee test swarm/M126/review/A_hierarchy/helical.py, whose log
gives h_F = 3 rho (75 rho - 128)/400 and w0 = 432 rho/625 for this field).

Field (as in helical.py, k = 1, r0 = 3/4): chi = (5/4) [ z + e1 U(r) sin(phi - z) ], e1 = 9/25, U a solution of the
modified Bessel equation of order 1 with U(3/4) = 1, U'(3/4) = rho. Base point p = (3/4, 0, 0) on the helix
r = 3/4, phi = z. u = (4/5)(d_z + d_phi) = (4/5)(-y, x, 1) (a Euclidean screw motion). Exact in Q[rho]: Taylor
polynomials at p in X = x - 3/4, Y = y, Z = z, truncated at total degree N = 5 (all derivatives used have order <= 4).

Checks from the statement's definitions: Delta chi = 0 at p to order 2; g(u, B) = 1 to order N - 1; B(p) = u(p) =
unit tangent of the helix; |B|^2(p) = 1; W(p) = mu(grad F, grad G, B) = 432 rho/625; the Hessian of psi
(d psi = mu(B, u, .)) on the normal plane at p has determinant -h_F = -3 rho (75 rho - 128)/400 (so it is definite
iff 0 < rho < 128/75). Then the member regular on the helix's axis, U = I_1(r)/I_1(3/4): rho numerically.
"""
import sys
import sympy as sp
import mpmath as mp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
def q(x):
    x = sp.Rational(x)
    return QQ(int(x.p), int(x.q))

ok = True
def report(name, res):
    global ok
    ok &= bool(res)
    print(('PASS ' if res else 'FAIL ') + name)

N = 5
P, X, Y, Z, rho = ring('X,Y,Z,rho', QQ)
def deg(m): return m[0] + m[1] + m[2]
def tr(p, n=N): return P({m: c for m, c in p.items() if deg(m) <= n})
def mul(a, b, n=N): return tr(a*b, n)
def series(coeffs, d):      # sum c_j d^j, d without constant term
    out, dp = P.zero, P.one
    for c in coeffs:
        out += c*dp; dp = mul(dp, d)
    return out
r0 = QQ(3, 4); e1 = QQ(9, 25)
# r = sqrt((r0+X)^2 + Y^2) = r0 sqrt(1 + v), v = (2 r0 X + X^2 + Y^2)/r0^2
v = (2*r0*X + X**2 + Y**2)*(1/r0**2)
binom = lambda al: [q(sp.binomial(al, j)) for j in range(N + 1)]
r = series(binom(sp.Rational(1, 2)), v)*r0
rinv = series(binom(sp.Rational(-1, 2)), v)*(1/r0)
# U^(j)(r0) from U'' = -U'/t + (1 + 1/t^2) U
t = sp.Symbol('t'); A_, B_ = [sp.Integer(1), sp.Integer(0)], [sp.Integer(0), sp.Integer(1)]
for j in range(1, N):
    A_.append(sp.diff(A_[j], t) + B_[j]*(1 + 1/t**2)); B_.append(A_[j] + sp.diff(B_[j], t) - B_[j]/t)
Uj = [P(q(A_[j].subs(t, sp.Rational(3, 4)))) + q(B_[j].subs(t, sp.Rational(3, 4)))*rho
      for j in range(N + 1)]
U = series([Uj[j]*q(sp.Rational(1, sp.factorial(j))) for j in range(N + 1)], r - r0)
cosZ = series([q(sp.Rational((-1)**(j//2), sp.factorial(j))) if j % 2 == 0 else QQ(0) for j in range(N + 1)], Z)
sinZ = series([q(sp.Rational((-1)**(j//2), sp.factorial(j))) if j % 2 == 1 else QQ(0) for j in range(N + 1)], Z)
xx = X + r0
chi = (Z + e1*mul(mul(U, Y*cosZ - mul(xx, sinZ)), rinv))*QQ(5, 4)
dX = lambda p: p.diff(X); dY = lambda p: p.diff(Y); dZ = lambda p: p.diff(Z)
grad = lambda p: [dX(p), dY(p), dZ(p)]
def c0(p): return P({m: c for m, c in p.items() if deg(m) == 0})
def low(p, n): return P({m: c for m, c in p.items() if deg(m) <= n})
lap = dX(dX(chi)) + dY(dY(chi)) + dZ(dZ(chi))
report('Delta chi = 0 at p to order 2', low(lap, 2) == 0)
B = grad(chi)
u = [(-Y)*QQ(4, 5), xx*QQ(4, 5), P.one*QQ(4, 5)]
uB = tr(sum((mul(u[i], B[i]) for i in range(3)), P.zero), N - 1)
report('g(u,B) = 1 to order N-1', uB == P.one)
T = [QQ(0), QQ(3, 5), QQ(4, 5)]
report('B(p) = unit helix tangent', [c0(b) for b in B] == [P(c) for c in T])
report('u(p) = unit helix tangent', [c0(a) for a in u] == [P(c) for c in T])
Fp = tr(sum((mul(B[i], B[i]) for i in range(3)), P.zero), N - 1)
report('|B|^2(p) = 1', c0(Fp) == P.one)
gF = grad(Fp)
Gp = tr(sum((mul(B[i], gF[i]) for i in range(3)), P.zero), N - 2)
gG = grad(Gp)
cols = [gF, gG, B]
M0 = sp.Matrix(3, 3, lambda i, j: c0(cols[int(j)][int(i)]).as_expr())
W0 = sp.factor(M0.det())
print('W(p) =', W0)
rs = sp.Symbol('rho')
report('W(p) = 432 rho/625', sp.expand(W0 - sp.Rational(432, 625)*rs) == 0)
# alpha = mu(B, u, .) = B x u (Euclidean); its derivative at p is the Hessian of psi there
alpha = [B[1]*u[2] - B[2]*u[1], B[2]*u[0] - B[0]*u[2], B[0]*u[1] - B[1]*u[0]]
report('alpha(p) = 0', all(c0(a) == 0 for a in alpha))
Hs = sp.Matrix(3, 3, lambda i, j: c0(grad(alpha[int(j)])[int(i)]).as_expr())
report('Hess psi symmetric at p', (Hs - Hs.T).applyfunc(sp.expand) == sp.zeros(3, 3))
n1 = sp.Matrix([1, 0, 0]); Tm = sp.Matrix(T); n2 = Tm.cross(n1)
HN = sp.Matrix([[(a.T*Hs*b)[0] for b in (n1, n2)] for a in (n1, n2)])
hF = sp.Rational(3, 400)*rs*(75*rs - 128)
print('Hess_N psi =', HN.applyfunc(sp.factor).tolist(), '  det =', sp.factor(HN.det()))
report('det Hess_N psi = -h_F (h_F of helical.py)', sp.expand(HN.det() + hF) == 0)
mp.mp.dps = 30
x0 = mp.mpf(3)/4
rho_I = mp.besseli(1, x0, derivative=1)/mp.besseli(1, x0)
hF_I = 3*rho_I*(75*rho_I - 128)/400
print('U = I_1(r)/I_1(3/4): rho =', mp.nstr(rho_I, 15), ' h_F =', mp.nstr(hF_I, 15), ' W =', mp.nstr(432*rho_I/625, 15))
report('regular member: 0 < rho < 128/75 (elliptic axis, W != 0)', 0 < rho_I < mp.mpf(128)/75)
print('ALL PASS' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
