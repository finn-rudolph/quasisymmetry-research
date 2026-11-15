"""Symbolic-n proof of the A-part row of Proposition C2 (and re-derivation of the stream row), polynomial bookkeeping.
Normal form B0 = e_z, u0 = (a,0,1); 2-jet symbols a, H11, H12, H13, H23 (H22 = a H13 - H11, H33 = -a H13), s, t, lam;
chi_3 = general cubic (q0..q9) with the harmonicity and level-3 constraints imposed at the very end.
Functions are E * g with E = w^n formal, g polynomial in (wb, z) and Laurent in w;  dx g = g_w + g_wb + n g / w, ...
The junk elements are scaled to be polynomial in the data:
  J1 : psi = w^n                                   (stream)
  J4s: chi_n = 2 kappa w^n, u = (a z f_xx, a z f_xy, -a f_x) + stream(psi = -a n Q wb w^(n-1))      (= 2 kappa * J4)
Output: the z-dependent Laurent coefficients of Delta[delta(u.grad F)]_{n-2} after inserting the level-(n+1) response."""
import sys, time
import sympy as sp

n, a = sp.symbols('n a')
w, wb, z = sp.symbols('w wb z')
H11, H12, H13, H23, s, t, lam = sp.symbols('H11 H12 H13 H23 s t lam')
I = sp.I
H22 = a * H13 - H11
H33 = -a * H13
H = sp.Matrix([[H11, H12, H13], [H12, H22, H23], [H13, H23, H33]])
u0 = sp.Matrix([a, 0, 1])
Hu0 = (H * u0).applyfunc(sp.expand)
assert Hu0[2] == 0
Um = sp.Matrix([[s, t - lam, Hu0[0]], [t + lam, -s, Hu0[1]], [-Hu0[0], -Hu0[1], 0]])   # Um[i,j] = d_j u_i
X = [(w + wb) / 2, (w - wb) / (2 * I), z]
Q = H11 - H22 + 2 * I * H12
kap = I * H13 - H23
KW = 10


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
vdot = lambda A, B: sum(A[i] * B[i] for i in range(3))
adv = lambda V, g: sum(V[k] * d(g, k) for k in range(3))


def terms(expr):
    """Laurent coefficients: dict (i, j, k) -> coefficient of w^i wb^j z^k (expr polynomial in all other symbols)"""
    P = sp.Poly(sp.expand(expr * w**KW), w, wb, z)
    return {(i - KW, j, k): c for (i, j, k), c in P.terms()}


# level 3 (kept symbolic; constraints imposed at the end)
cc = sp.symbols('q0:10')
xs, ys, zs = sp.symbols('xs ys zs')
mon3 = [xs**i * ys**j * zs**(3 - i - j) for i in range(4) for j in range(4 - i)]
chi3 = sum(c * m for c, m in zip(cc, mon3))
H3 = lambda f: sp.Matrix(3, 3, lambda i, j: sp.diff(f, [xs, ys, zs][i], [xs, ys, zs][j]))
FF = 2 * H3(sp.diff(chi3, zs)) + 2 * H * H
con = list(sp.Poly(sp.diff(chi3, xs, 2) + sp.diff(chi3, ys, 2) + sp.diff(chi3, zs, 2), xs, ys, zs).coeffs())
con += list(FF * u0 + 2 * Um.T * H * sp.Matrix([0, 0, 1]))
sol3 = sp.solve(con, cc, dict=True)[0]
gchi3 = [sp.diff(chi3, v).subs({xs: X[0], ys: X[1], zs: X[2]}) for v in (xs, ys, zs)]
FFx = [sum(FF[i, j] * X[j] for j in range(3)) for i in range(3)]
He = [H[i, 2] for i in range(3)]
print('level-3: solved', sorted(sol3, key=str), flush=True)


def level_n_ok(chi_n, u):
    eqs = [lap(chi_n), sum(d(u[k], k) for k in range(3)), D(chi_n) + u[2]] + [D(d(chi_n, i)) - d(u[i], 2) for i in range(3)]
    return all(sp.expand(e * w**KW) == 0 for e in eqs)


def run(name, chi_n, u, maxdeg=3):
    t0 = time.time()
    print(name, 'level-n kernel:', level_n_ok(chi_n, u), flush=True)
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
    unknowns = list(cs) + [c for dd_ in ds for c in dd_]
    lin = []
    for e in eqs:
        lin.extend(terms(e).values())
    sol = sp.solve(lin, unknowns, dict=True)
    assert sol, 'no response: not junk'
    sol = sol[0]
    free = [v for v in unknowns if v not in sol]
    sub0 = {v: 0 for v in free}
    print(name, 'response solved, free parameters', len(free), 'time', round(time.time() - t0, 1), flush=True)
    dens = set()
    for v_ in sol.values():
        den = sp.fraction(sp.together(v_))[1]
        for fac, _m in sp.factor_list(den)[1]:
            dens.add(fac)
    print(name, 'denominator factors of the response:', sorted(dens, key=str), flush=True)
    expr = vdot(u, FFx) + 2 * vdot(un, He) + 2 * D(vdot(gchi3, gchi)) + 2 * adv(Ux, vdot(Hx, gchi)) \
        + 2 * D(vdot(Hx, grad(chi1))) + 2 * adv(Ux, d(chi1, 2))
    T = terms(lap(expr))
    print(name, 'image expanded,', len(T), 'Laurent terms, time', round(time.time() - t0, 1), flush=True)
    out = {}
    for key in sorted(T):
        if key[2] == 0:
            continue
        c = T[key]
        c = c.subs(sol).subs(sub0)
        c = sp.cancel(sp.together(c.subs(sol3)))
        out[key] = c
        print(name, ' coefficient of w^(n%+d) wb^%d z^%d:' % key, 'ZERO' if c == 0 else '(computed, %d ops)' % sp.count_ops(c),
              'time', round(time.time() - t0, 1), flush=True)
    # also: does the image depend on the free response parameters only through absorbed terms?  (set to zero above)
    return out


nfac4 = n * (n - 1) * (n - 2) * (n - 3)
which = sys.argv[1] if len(sys.argv) > 1 else 'J4'
if which in ('J1', 'both'):
    o1 = run('J1', sp.Integer(0), [I * n / w, -n / w, sp.Integer(0)])
    pred = {(-3, 0, 1): -8 * n * (n - 1) * (n - 2) * Q * kap}
    for key, c in o1.items():
        print('J1', key, 'matches prediction:', sp.simplify(c - pred.get(key, 0)) == 0, flush=True)
if which in ('J4', 'both'):
    f = 2 * kap
    psi = -a * n * Q * wb / w
    u4 = [a * z * d(d(f, 0), 0) + d(psi, 1), a * z * d(d(f, 0), 1) - d(psi, 0), -a * d(f, 0)]
    o4 = run('J4s', f, u4)
    pred = {(-4, 1, 1): 8 * a * kap * nfac4 * Q**2, (-4, 0, 2): 8 * I * a * kap**2 * nfac4 * Q}
    for key, c in o4.items():
        if key == (-3, 0, 1):
            print('J4s', key, 'alpha-type coefficient (not needed), ops', sp.count_ops(c), flush=True)
            continue
        print('J4s', key, 'matches prediction:', sp.simplify(sp.expand(c - pred.get(key, 0))) == 0, flush=True)
