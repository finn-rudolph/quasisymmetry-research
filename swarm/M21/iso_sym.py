"""Second-generation images of the isotropic junk directions J1 (stream psi = w^n) and J4 (A-part f = w^n with its
stream correction), w = x + i y, for SYMBOLIC n, in the normal form B0 = e_z, u0 = (a,0,1), symbolic 2-jet and chi_3.
Functions are written as E * g(w, wb, z) with E = w^n formal; dx(g) = g_w + g_wb + n g / w, etc.
Output: coefficients of the z-dependent monomials of Delta[delta(u.grad F)]_{n-2} (the part outside P(x,y))."""
import sys, time
import sympy as sp

n, a = sp.symbols('n a')
w, wb, z = sp.symbols('w wb z')
H11, H22, H12, H23, s, t, lam = sp.symbols('H11 H22 H12 H23 s t lam')
I = sp.I
H13 = (H11 + H22) / a
H33 = -H11 - H22
H = sp.Matrix([[H11, H12, H13], [H12, H22, H23], [H13, H23, H33]])
u0 = sp.Matrix([a, 0, 1])
Hu0 = H * u0
assert sp.simplify(Hu0[2]) == 0
Um = sp.Matrix([[s, t - lam, Hu0[0]], [t + lam, -s, Hu0[1]], [-Hu0[0], -Hu0[1], 0]])   # Um[i,j] = d_j u_i
X = [(w + wb) / 2, (w - wb) / (2 * I), z]                                           # x, y, z


def d(g, k):
    if k == 0:
        return sp.diff(g, w) + sp.diff(g, wb) + n * g / w
    if k == 1:
        return I * (sp.diff(g, w) - sp.diff(g, wb) + n * g / w)
    return sp.diff(g, z)


def grad(g):
    return [d(g, k) for k in range(3)]


def lap(g):
    return sum(d(d(g, k), k) for k in range(3))


def D(g):
    return a * d(g, 0) + d(g, 2)


Hx = [sum(H[i, j] * X[j] for j in range(3)) for i in range(3)]
Ux = [sum(Um[i, j] * X[j] for j in range(3)) for i in range(3)]


def vdot(A, B):
    return sum(A[i] * B[i] for i in range(3))


def adv(V, g):
    """(V.grad) g for a polynomial vector V (no E factor) and an E-function g"""
    return sum(V[k] * d(g, k) for k in range(3))


def laurent_terms(expr):
    """expr = sum c_{ijk} w^i wb^j z^k (i may be negative): dict (i,j,k) -> c"""
    num, den = sp.fraction(sp.together(expr))
    Pd = sp.Poly(den, w, wb, z)
    assert len(Pd.terms()) == 1, den
    (mi, mj, mk), cden = Pd.terms()[0]
    assert mj == 0 and mk == 0
    Pn = sp.Poly(num, w, wb, z)
    return {(i - mi, j, k): sp.cancel(c / cden) for (i, j, k), c in Pn.terms()}


def level_n_ok(chi_n, u):
    eqs = [lap(chi_n), sum(d(u[k], k) for k in range(3)), D(chi_n) + u[2]] + [D(d(chi_n, i)) - d(u[i], 2) for i in range(3)]
    return all(sp.simplify(e) == 0 for e in eqs)


def response(chi_n, u, maxdeg=3):
    """solve the level-(n+1) equations by an ansatz; returns chi_{n+1}, u_n (free kernel parameters set to 0)"""
    mons = [(j, k) for j in range(maxdeg + 1) for k in range(maxdeg + 1 - j)]
    cs = sp.symbols('c0:%d' % len(mons))
    ds = [sp.symbols('d%d_0:%d' % (i, len(mons))) for i in range(3)]
    chi1 = sum(c * w**(1 - j - k) * wb**j * z**k for c, (j, k) in zip(cs, mons))
    un = [sum(c * w**(-j - k) * wb**j * z**k for c, (j, k) in zip(ds[i], mons)) for i in range(3)]
    gchi = grad(chi_n)
    eqs = [lap(chi1), sum(d(un[k], k) for k in range(3))]
    for i in range(3):
        rhs = D(d(chi1, i)) + sum(H[i, j] * u[j] for j in range(3)) - adv(Hx, u[i]) + adv(Ux, gchi[i]) \
            - sum(Um[i, j] * gchi[j] for j in range(3))
        eqs.append(d(un[i], 2) - rhs)
    eqs.append(un[2] + D(chi1) + vdot(u, Hx) + vdot(Ux, gchi))
    unknowns = list(cs) + [c for dd in ds for c in dd]
    lin = []
    for e in eqs:
        lin.extend(laurent_terms(e).values())
    sol = sp.solve(lin, unknowns, dict=True)
    if not sol:
        return None
    sol = sol[0]
    free = [v for v in unknowns if v not in sol]
    sub0 = {v: 0 for v in free}
    chi1 = chi1.subs(sol).subs(sub0)
    un = [c.subs(sol).subs(sub0) for c in un]
    return chi1, un, len(free)


# level 3: chi_3 general cubic, harmonic, with the three constraints  FF u0 = -2 U^T H e_z   (FF = Hess F(0))
cc = sp.symbols('q0:10')
xs, ys, zs = sp.symbols('xs ys zs')
mon3 = [xs**i * ys**j * zs**(3 - i - j) for i in range(4) for j in range(4 - i)]
chi3 = sum(c * m for c, m in zip(cc, mon3))
H3 = lambda f: sp.Matrix(3, 3, lambda i, j: sp.diff(f, [xs, ys, zs][i], [xs, ys, zs][j]))
FF = 2 * H3(sp.diff(chi3, zs)) + 2 * H * H                     # constant matrix
con = list(sp.Poly(sp.diff(chi3, xs, 2) + sp.diff(chi3, ys, 2) + sp.diff(chi3, zs, 2), xs, ys, zs).coeffs())
con += list(FF * u0 + 2 * Um.T * H * sp.Matrix([0, 0, 1]))
sol3 = sp.solve(con, cc, dict=True)[0]
chi3 = chi3.subs(sol3)
FF = FF.subs(sol3)
free3 = [c for c in cc if c not in sol3]
print('level-3 free parameters:', free3, flush=True)
gchi3 = [sp.diff(chi3, v).subs({xs: X[0], ys: X[1], zs: X[2]}) for v in (xs, ys, zs)]   # polynomial vector
FFx = [sum(FF[i, j] * X[j] for j in range(3)) for i in range(3)]
He = [H[i, 2] for i in range(3)]


def second_generation(chi_n, u, chi1, un):
    gchi = grad(chi_n)
    expr = vdot(u, FFx) + 2 * vdot(un, He) + 2 * D(vdot(gchi3, gchi)) + 2 * adv(Ux, vdot(Hx, gchi)) \
        + 2 * D(vdot(Hx, grad(chi1))) + 2 * adv(Ux, d(chi1, 2))
    res = {}
    for (i, j, k), c in laurent_terms(lap(expr)).items():
        if k > 0:
            res[(i, j, k)] = sp.factor(c)
    return res


t0 = time.time()
# J1: stream psi = w^n
u_J1 = [I * n / w, -n / w, sp.Integer(0)]
chi_J1 = sp.Integer(0)
print('J1 level-n ok:', level_n_ok(chi_J1, u_J1), flush=True)
r1 = response(chi_J1, u_J1)
print('J1 response found:', r1 is not None, 'free params', None if r1 is None else r1[2], 'time', round(time.time() - t0, 1), flush=True)
im1 = second_generation(chi_J1, u_J1, r1[0], r1[1])
print('J1 image (z-dependent monomials w^i wb^j z^k -> coefficient):')
for key in sorted(im1):
    print('  ', key, im1[key])
sys.stdout.flush()
if len(sys.argv) < 2 or sys.argv[1] != 'J4':
    sys.exit(0)
# J4: A-part f = w^n, u = (a z f_xx, a z f_xy, -a f_x) + stream correction psi = cpsi * wb * w^(n-1)
Q = H11 - H22 + 2 * I * H12
cpsi = -a * n * Q / (2 * (I * H13 - H23))
f = sp.Integer(1)
psi = cpsi * wb / w
u_J4 = [a * z * d(d(f, 0), 0) + d(psi, 1), a * z * d(d(f, 0), 1) - d(psi, 0), -a * d(f, 0)]
print('J4 level-n ok:', level_n_ok(f, u_J4), flush=True)
r4 = response(f, u_J4)
print('J4 response found:', r4 is not None, 'free params', None if r4 is None else r4[2], 'time', round(time.time() - t0, 1), flush=True)
im4 = second_generation(f, u_J4, r4[0], r4[1])
print('J4 image:')
for key in sorted(im4):
    print('  ', key, im4[key])
keys = sorted(set(im1) | set(im4))
print('2x2 minors of the coefficient matrix (rows J1, J4):')
for i1 in range(len(keys)):
    for i2 in range(i1 + 1, len(keys)):
        k1, k2 = keys[i1], keys[i2]
        m = sp.factor(im1.get(k1, 0) * im4.get(k2, 0) - im1.get(k2, 0) * im4.get(k1, 0))
        print('  ', k1, k2, ':', m)
print('time', round(time.time() - t0, 1))
