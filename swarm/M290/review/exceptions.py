"""Referee check (M290): the exceptions E1, E2, E3, the re-split forms, a vacuum analogue V2, and A4 for translations.

Independent of the lane's code: Cartesian coordinates, sympy, my own operators.
gamma = 0 fields are polynomials in x, y, E = e^{i lam z}, Ebar = e^{-i lam z}; d_z acts as i lam (E d_E - Ebar d_Ebar),
so T is an exact polynomial and "T = 0" below is an exact symbolic identity (all amplitudes, all points).
E3 contains Bessel functions: exact symmetry check by sympy, T at points by mpmath (40 digits) through lambdify.
"""
import time
import sympy as sp
import mpmath as mp

t0 = time.time()
x, y, z = sp.symbols('x y z', real=True)
E, Eb = sp.symbols('E Ebar')
lam = sp.symbols('lam', positive=True)
a0, b0, a1, b1, p1, p2, bb = sp.symbols('a0 b0 a1 b1 p1 p2 b', real=True)
I = sp.I
X = (x, y, z)


def dz_poly(f):
    return sp.expand(I * lam * (E * sp.diff(f, E) - Eb * sp.diff(f, Eb)))


def d_poly(f, i):
    return sp.expand(sp.diff(f, X[i])) if i < 2 else dz_poly(f)


def reduce_EE(f):
    """Use E * Ebar = 1."""
    f = sp.expand(f)
    p = sp.Poly(f, E, Eb)
    out = 0
    for (i, j), c in p.terms():
        k = min(i, j)
        out += c * E ** (i - k) * Eb ** (j - k)
    return sp.expand(out)


def conj_poly(f):
    """Complex conjugate of a polynomial in x, y, E, Ebar with coefficients in Q(i, a0, ...): swap E <-> Ebar."""
    f = sp.expand(f)
    return sp.expand(sp.conjugate(f).subs({sp.conjugate(E): Eb, sp.conjugate(Eb): E}, simultaneous=True))


def re_field(c, F):
    return [reduce_EE((c * f + conj_poly(c * f)) / 2) for f in F]


w, wb = x + I * y, x - I * y
N0 = [E, I * E, 0]
N1 = [w * E, I * w * E, 0]
M0 = [-I * lam * wb * E / 2, lam * wb * E / 2, E]


def curl(B, d):
    return [d(B[2], 1) - d(B[1], 2), d(B[0], 2) - d(B[2], 0), d(B[1], 0) - d(B[0], 1)]


def div(B, d):
    return d(B[0], 0) + d(B[1], 1) + d(B[2], 2)


def apply(B, f, d):
    return sp.expand(B[0] * d(f, 0) + B[1] * d(f, 1) + B[2] * d(f, 2))


def Tdet(B, d, red=lambda f: sp.expand(f)):
    F = red(B[0] ** 2 + B[1] ** 2 + B[2] ** 2)
    G = red(apply(B, F, d))
    H = red(apply(B, G, d))
    M = sp.Matrix([[red(d(f, i)) for i in range(3)] for f in (F, G, H)])
    return red(M.det(method='berkowitz')), F


def lie(u, B, d):
    """[u, B] = (u.grad) B - (B.grad) u."""
    return [sp.expand(apply(u, B[i], d) - apply(B, u[i], d)) for i in range(3)]


def screw(m, k, ax, ay):
    """m d_z - k d_theta about the vertical axis through (ax, ay)."""
    return [-k * (-(y - ay)), -k * (x - ax), m]


def show(name, val):
    print('  %-62s %s' % (name, val), flush=True)


print('== gamma = 0 modes: curl B - lam B, div B (exact)')
for nm, F in (('N0', N0), ('N1', N1), ('M0', M0)):
    cu = curl(F, d_poly)
    show(nm, ([sp.simplify(cu[i] - lam * F[i]) for i in range(3)], sp.simplify(div(F, d_poly))))

c0, c1 = a0 + I * b0, a1 + I * b1
red = reduce_EE

print('== E1: B = Re[c0 N0 + c1 N1], B0 = 0')
B = [sp.expand(u + v) for u, v in zip(re_field(c0, N0), re_field(c1, N1))]
T, F = Tdet(B, d_poly, red)
show('T (exact, all c0, c1, all points)', sp.simplify(T))
show('B_z', B[2])
w0 = sp.expand(-c0 / c1 * sp.conjugate(c1) / sp.conjugate(c1))
w0 = -c0 * sp.conjugate(c1) / (a1 ** 2 + b1 ** 2)
ax, ay = sp.expand(sp.re(w0)), sp.expand(sp.im(w0))
u = screw(2, lam, ax, ay)
show('[u, B], u = (2,lam) screw about w0 = -c0/c1', [sp.simplify(red(v)) for v in lie(u, B, d_poly)])
show('|B|^2 - |c1|^2 |w - w0|^2', sp.simplify(F - (a1 ** 2 + b1 ** 2) * ((x - ax) ** 2 + (y - ay) ** 2)))
# summands: is Re[c0 N0] invariant under the (2,lam) screw about w0?  is Re[c1 N1]?
show('[u, Re c0 N0]', [sp.simplify(red(v)) for v in lie(u, re_field(c0, N0), d_poly)][:2])
show('|Re c0 N0|^2 (isodynamic summand)', sp.simplify(red(sum(v ** 2 for v in re_field(c0, N0)))))
# field lines of the sum in a plane z = const: B_x + i B_y = conj(c1 (w - w0) E): a saddle (X-point) at w0
Bc = sp.expand(B[0] + I * B[1])
show('B_x + i B_y - conj(c1 (w - w0) E)', sp.simplify(Bc - conj_poly(sp.expand(c1 * (w - (ax + I * ay)) * E))))

print('== E2: B = Re[c0 M0 + c1 N0], B0 = 0')
B = [sp.expand(u + v) for u, v in zip(re_field(c0, M0), re_field(c1, N0))]
T, F = Tdet(B, d_poly, red)
show('T (exact)', sp.simplify(T))
abar = 2 * c1 / (I * lam * c0)
aa = sp.conjugate(abar)
ax, ay = sp.simplify(sp.re(aa)), sp.simplify(sp.im(aa))
u = screw(0, -1, ax, ay)   # d_theta about a
show('[d_theta about a, B], conj(a) = 2 c1/(i lam c0)', [sp.simplify(red(v)) for v in lie(u, B, d_poly)])
show('|Re c1 N0|^2 (isodynamic summand)', sp.simplify(red(sum(v ** 2 for v in re_field(c1, N0)))))

print('== E2 re-split: Re M0 about 0 plus Re M0 about p = (p1, p2) (two axisymmetric fields, parallel axes)')
shift = lambda F, q1, q2: [sp.expand(sp.sympify(f).subs({x: x - q1, y: y - q2}, simultaneous=True)) for f in F]
S = [sp.expand(u + v) for u, v in zip(re_field(1, M0), re_field(1, shift(M0, p1, p2)))]
mid = [sp.expand(2 * v) for v in re_field(1, shift(M0, p1 / 2, p2 / 2))]
show('Re M0 + Re M0(. - p) - 2 Re M0(. - p/2)', [sp.simplify(S[i] - mid[i]) for i in range(3)])
T, F = Tdet(S, d_poly, red)
show('T of the sum (exact)', sp.simplify(T))
# generic weights: alpha M0(.-p) + beta M0(.-q) = (alpha+beta) M0(.-(alpha p + beta q)/(alpha+beta))
al, be, q1, q2 = sp.symbols('alpha beta q1 q2', real=True)
S2 = [sp.expand(al * u + be * v) for u, v in zip(M0, shift(M0, q1, q2))]
cm = [sp.expand((al + be) * v) for v in shift(M0, be * q1 / (al + be), be * q2 / (al + be))]
show('alpha M0 + beta M0(. - q) - (alpha+beta) M0(. - beta q/(alpha+beta))', [sp.simplify(S2[i] - cm[i]) for i in range(3)])
# Re M0 as a tube: axisymmetric flux psi = r^2 cos(lam z)/2, B_z on the axis = cos(lam z)
Bre = re_field(1, M0)
Bre_trig = [sp.simplify(v.subs({E: sp.exp(I * lam * z), Eb: sp.exp(-I * lam * z)}).rewrite(sp.cos)) for v in Bre]
show('Re M0 (Cartesian, trig form)', Bre_trig)

print('== E4 (found by the referee, review/gamma0_pairs.txt): B = Re M0 + (lam/2) Re N1, B0 = 0')
B = [sp.expand(u + v) for u, v in zip(re_field(1, M0), re_field(lam / 2, N1))]
T, F = Tdet(B, d_poly, red)
show('T (exact, all points)', sp.simplify(T))
show('[d_x + d_y, B] (translation along (1,1,0))', [sp.simplify(red(v)) for v in lie([1, 1, 0], B, d_poly)])
Bt = [sp.simplify(v.subs({E: sp.exp(I * lam * z), Eb: sp.exp(-I * lam * z)}).rewrite(sp.cos)) for v in B]
show('B (trig form): depends on x - y and z only', Bt)
show('B . (1,1,0)/sqrt2, B . (1,-1,0)/sqrt2, B_z', [sp.simplify((Bt[0] + Bt[1]) / sp.sqrt(2)), sp.simplify((Bt[0] - Bt[1]) / sp.sqrt(2)), Bt[2]])
tt = sp.symbols('t', real=True)
Bg = [sp.expand(u + v) for u, v in zip(re_field(1, M0), re_field(tt, N1))]
show('[d_x + d_y, Re M0 + t Re N1] for general t (vanishes only at t = lam/2)', [sp.factor(red(v)) for v in lie([1, 1, 0], Bg, d_poly)][:1])

print('== E5 (referee): shared horizontal translation. B0 = 0, B1 = Re N0 ((1,lam) screw), B2 = (0, sin lam x, cos lam x) (d_z)')
B2t = [sp.Integer(0), sp.sin(lam * x), sp.cos(lam * x)]
B1t = [sp.cos(lam * z), -sp.sin(lam * z), sp.Integer(0)]
dt = lambda f, i: sp.diff(f, X[i])
show('curl B2 - lam B2, div B2', ([sp.simplify(curl(B2t, dt)[i] - lam * B2t[i]) for i in range(3)], div(B2t, dt)))
show('[d_z, B2], [d_theta, B2]', ([sp.simplify(v) for v in lie([0, 0, 1], B2t, dt)],
                                  [sp.simplify(v) for v in lie(screw(0, -1, 0, 0), B2t, dt)]))
show('[(1,lam) screw about 0, Re N0]', [sp.simplify(v) for v in lie(screw(1, lam, 0, 0), B1t, dt)])
show('d_y of B1 + B2 (the sum is y-invariant, hence T = 0)', [sp.diff(B1t[i] + B2t[i], y) for i in range(3)])

print('== E1 re-split: N1 about p plus N1 about q is 2 N1 about the midpoint (no tubes: B_z = 0, X-type null line)')
S = [sp.expand(u + v) for u, v in zip(re_field(1, shift(N1, p1, p2)), re_field(1, shift(N1, q1, q2)))]
mid = [sp.expand(2 * v) for v in re_field(1, shift(N1, (p1 + q1) / 2, (p2 + q2) / 2))]
show('Re N1(.-p) + Re N1(.-q) - 2 Re N1(.-(p+q)/2)', [sp.simplify(S[i] - mid[i]) for i in range(3)])

print('== V2 (vacuum, not z-periodic): B0 = b z_hat, B1 = grad(x^2 + y^2 - 2 z^2) (d_theta), B2 = (p1, p2, 0) (d_z)')
dc = lambda f, i: sp.expand(sp.diff(f, X[i]))
phi = x ** 2 + y ** 2 - 2 * z ** 2
B1v = [sp.diff(phi, v) for v in X]
B = [sp.expand(bb * int(i == 2) + B1v[i] + (p1, p2, 0)[i]) for i in range(3)]
show('curl B, div B', (curl(B, dc), div(B, dc)))
T, F = Tdet(B, dc)
show('T (exact, all b, p)', sp.simplify(T))
u = screw(0, -1, -p1 / 2, -p2 / 2)
show('[d_theta about -p/2, B]', [sp.simplify(v) for v in lie(u, B, dc)])
show('[d_theta, B1], [d_z, B1]', ([sp.simplify(v) for v in lie(screw(0, -1, 0, 0), B1v, dc)],
                                  [sp.simplify(v) for v in lie([0, 0, 1], B1v, dc)]))
show('[d_z, B2], [d_theta, B2]', ([0, 0, 0], [sp.simplify(v) for v in lie(screw(0, -1, 0, 0), [p1, p2, 0], dc)]))
# two vacuum mirror fields about parallel axes
S = [sp.expand(bb * int(i == 2) + sp.diff(phi.subs({x: x - p1, y: y - p2}), X[i]) + sp.diff(phi.subs({x: x - q1, y: y - q2}), X[i]))
     for i in range(3)]
mid = [sp.expand(bb * int(i == 2) + 2 * sp.diff(phi.subs({x: x - (p1 + q1) / 2, y: y - (p2 + q2) / 2}), X[i])) for i in range(3)]
show('mirror(.-p) + mirror(.-q) - 2 mirror(.-(p+q)/2)', [sp.simplify(S[i] - mid[i]) for i in range(3)])
# tube structure of b z_hat + grad phi about the axis: flux psi = r^2 (b - 4 z)/2; |B|^2 not a flux function
r2 = x ** 2 + y ** 2
psi = r2 * (bb - 4 * z) / 2
Bm = [B1v[0], B1v[1], bb + B1v[2]]
show('B . grad psi (flux function of the mirror field)', sp.simplify(sum(Bm[i] * sp.diff(psi, X[i]) for i in range(3))))
Fm = sp.expand(sum(v ** 2 for v in Bm))
show('d|B|^2 ^ d psi (z-component; nonzero: not isodynamic)', sp.factor(sp.diff(Fm, x) * sp.diff(psi, y) - sp.diff(Fm, y) * sp.diff(psi, x)),)
show('d|B|^2 ^ d psi (x-component)', sp.factor(sp.diff(Fm, y) * sp.diff(psi, z) - sp.diff(Fm, z) * sp.diff(psi, y)))

print('== A4 for translations: planar equilibrium plus a uniform axial field')
# B = z_hat x grad psi + I(psi) z_hat; take psi = x^2 + 2 y^2, I = psi, p = -6 psi - psi^2/2 (Delta psi + (p + I^2/2)' = 0)
psi = x ** 2 + 2 * y ** 2
Ipsi = psi
pr = -6 * psi - psi ** 2 / 2
Bp = [-sp.diff(psi, y), sp.diff(psi, x), Ipsi]
cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
J = curl(Bp, dc)
show('J x B - grad p (base equilibrium, I\' = 1, p\'\' = -1)', [sp.simplify(v) for v in
                                                            [cross(J, Bp)[i] - sp.diff(pr, X[i]) for i in range(3)]])
cc = sp.symbols('c', real=True)
B2 = [Bp[0], Bp[1], Bp[2] + cc]          # B' = B + c z_hat: same psi, I_2 = I + c
p2 = pr - cc * psi
show('J\' x B\' - grad(p - c psi)  (B\' = B + c z_hat)', [sp.simplify(v) for v in
                                                      [cross(curl(B2, dc), B2)[i] - sp.diff(p2, X[i]) for i in range(3)]])
Bs = [Bp[i] + B2[i] for i in range(3)]   # the sum B + B' = 2B + c z_hat
ps = 4 * pr - 2 * cc * psi
show('J_s x B_s - grad(4p - 2c psi)  (sum of the two equilibria)', [sp.simplify(v) for v in
                                                                 [cross(curl(Bs, dc), Bs)[i] - sp.diff(ps, X[i]) for i in range(3)]])
show('I_2^2 - (a^2 I^2 + const) with a = 1: (I + c)^2 - I^2 =', sp.expand((Ipsi + cc) ** 2 - Ipsi ** 2))
show('|grad psi|^2 on the surfaces (not constant: generic)', sp.expand(sp.diff(psi, x) ** 2 + sp.diff(psi, y) ** 2))
# shared u: u = p'(psi) z_hat (not Killing, p'' = -1); B x u = p' grad psi = grad p for both B and B'
print('  (both pairs share u = p\'(psi) z_hat; B x z_hat = B\' x z_hat = grad psi)')

print('== E3: B = b L(. - a) + Re[c N0]; exact symmetry and T at points')
xs = sp.symbols('xs')
ax, ay = sp.Rational(3, 10), sp.Rational(-1, 5)
rho = sp.sqrt((x - ax) ** 2 + (y - ay) ** 2)
lam1 = 1
Lx = -sp.besselj(1, rho) * (y - ay) / rho
Ly = sp.besselj(1, rho) * (x - ax) / rho
Lz = sp.besselj(0, rho)
cN = sp.Rational(3, 5) + sp.Rational(2, 5) * I
N0r = [sp.re(cN) * sp.cos(z) - sp.im(cN) * sp.sin(z), -sp.re(cN) * sp.sin(z) - sp.im(cN) * sp.cos(z), 0]
# check N0r = Re[c N0]
show('N0r - Re[c (1,i,0) e^{iz}]', [sp.simplify(sp.expand_complex(N0r[i] - sp.re(cN * [1, I, 0][i] * sp.exp(I * z))))
                                     for i in range(3)])
B3 = [Lx + N0r[0], Ly + N0r[1], Lz]
u = [(y - ay), -(x - ax), 1]             # d_z - lam d_theta about a, lam = 1
dsym = lambda f, i: sp.diff(f, X[i])
br = [sp.simplify(apply(u, B3[i], dsym) - apply(B3, u[i], dsym)) for i in range(3)]
show('[u, B] with u = d_z - d_theta about a (exact simplify)', br)
show('[u, Re c N0] (N0 alone: invariant under the screw about a)', [sp.simplify(apply(u, N0r[i], dsym) - apply(N0r, u[i], dsym)) for i in range(3)])
show('[u, L(. - a)]', [sp.simplify(apply(u, [Lx, Ly, Lz][i], dsym) - apply([Lx, Ly, Lz], u[i], dsym)) for i in range(3)])
print('  So E3 is the shared-symmetry sum (b L(.-a), u) + (Re c N0, u); T = 0 follows from [u, B] = 0 (u != 0).')
print('  (T at points for E3 by sympy differentiation of the Bessel expressions exceeded 2 GB; not needed after the')
print('   exact symmetry check, and the lane certifies it with its jets, out/b_axes.txt.)')
print('done in %.0f s' % (time.time() - t0))
