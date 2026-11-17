"""M32 x1: machine checks of the axis lemma (theorem.md, Lemmas 1, 2) and of the near-axis dictionary (Section 2).

Part A (sympy, exact): the identity behind Lemma 1 for arbitrary polynomial chi, u:
        grad([u, B]) = (u.grad) h + [h, N] - (B.grad) N,     B = grad chi, h = Hess chi, N = grad u (N_ij = d_j u_i).
Part B (sympy, exact): the first-order near-axis forms (Landreman-Sengupta) satisfy Lemma 2 (b), (c), (d) identically
        modulo the Riccati equation.
Part C (exact mod p, M16's jet library vj.py): random GENERAL stage-4 jets at an axis-type point (u(0) = B(0) = e_z,
        grad F(0) = 2 e_x) with non-zero strain: the Frenet data of the field line through 0 (computed from chi alone)
        and the strain (computed from u) satisfy Lemma 2 (a)-(d):
            d_b u_n = -tau,   s1 = -kappa',   (tau + s2)' = 2 (P s2 - T s1),   Hess_perp psi = [[-T-tau-2 s2, P+s1],[P+s1, T-tau]],
            (P + s1)' = -2 s2 (T - tau),   (T + s2)' = 2 (P s2 - tau s1).
"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M16'))
ok_all = True

# ------------------------------------------------------------------ Part A
import sympy as sp
x, y, z = sp.symbols('x y z')
X = (x, y, z)
import random
random.seed(7)


def rpoly(deg):
    return sum(random.randint(-3, 3) * x**i * y**j * z**k for i in range(deg + 1) for j in range(deg + 1 - i) for k in range(deg + 1 - i - j))


chi = rpoly(4)
u = [rpoly(3) for _ in range(3)]
B = [sp.diff(chi, v) for v in X]
h = sp.Matrix(3, 3, lambda i, j: sp.diff(chi, X[i], X[j]))
N = sp.Matrix(3, 3, lambda i, j: sp.diff(u[i], X[j]))
br = [sum(u[k] * sp.diff(B[i], X[k]) - B[k] * sp.diff(u[i], X[k]) for k in range(3)) for i in range(3)]
lhs = sp.Matrix(3, 3, lambda i, j: sp.diff(br[i], X[j]))
udh = sp.Matrix(3, 3, lambda i, j: sum(u[k] * sp.diff(h[i, j], X[k]) for k in range(3)))
BdN = sp.Matrix(3, 3, lambda i, j: sum(B[k] * sp.diff(N[i, j], X[k]) for k in range(3)))
resA = (lhs - (udh + h * N - N * h - BdN)).applyfunc(sp.expand)
okA = resA == sp.zeros(3, 3)
print('Part A: grad[u,B] = (u.grad)h + [h,N] - (B.grad)N for random polynomial (chi, u):', okA)
ok_all &= okA

# ------------------------------------------------------------------ Part B
l = sp.symbols('l')
nu, eta = sp.symbols('nu eta', nonzero=True)
kap = sp.Function('kappa')(l); tau = sp.Function('tau')(l); sig = sp.Function('sigma')(l)
ric = -nu * (eta**4 / kap**4 + 1 + sig**2) - 2 * tau * eta**2 / kap**2          # sigma' by the Riccati equation


def D(e):
    """d/dl with sigma' replaced by the Riccati right-hand side"""
    return sp.diff(e, l).subs(sp.Derivative(sig, l), ric)


s1 = -sp.diff(kap, l) / kap                    # B0 = 1
s2 = kap**2 * ric / (2 * eta**2)
Pq = sp.diff(kap, l) / kap - nu * sig
Tq = tau + nu * eta**2 / kap**2
c_res = sp.simplify(D(tau + s2) - 2 * (Pq * s2 - Tq * s1))
Q = sp.Matrix([[-Tq - tau - 2 * s2, Pq + s1], [Pq + s1, Tq - tau]])
Qna = nu * sp.Matrix([[kap**2 * (1 + sig**2) / eta**2, -sig], [-sig, eta**2 / kap**2]])
d_res = (Q - Qna).applyfunc(sp.simplify)
e_res = sp.simplify(D(Pq + s1) + 2 * s2 * (Tq - tau))
f_res = sp.simplify(D(Tq + s2) - 2 * (Pq * s2 - tau * s1))
okB = (c_res == 0) and d_res == sp.zeros(2, 2) and e_res == 0 and f_res == 0
print('Part B: near-axis first order satisfies Lemma 2 (c):', c_res == 0, ' (d):', d_res == sp.zeros(2, 2),
      ' (e):', e_res == 0, ' (f):', f_res == 0, ' det Q = nu^2:', sp.simplify(Qna.det() - nu**2) == 0)
ok_all &= okB

# ------------------------------------------------------------------ Part C
from vj import Ring, Stage, inv, solve_affine, hom
p = 67108859
L = 4
S = Stage(L, p)
R = S.R
lev, rlev = S.collev, S.rowlev
rng = np.random.default_rng(11)
half = inv(2, p)


def mul(a, b):
    return R.mul(a % p, b % p)


def dot3(a, b):
    return R.red(sum(mul(a[k], b[k]) for k in range(3)))


def cross3(a, b):
    return [R.red(mul(a[1], b[2]) - mul(a[2], b[1])), R.red(mul(a[2], b[0]) - mul(a[0], b[2])), R.red(mul(a[0], b[1]) - mul(a[1], b[0]))]


def const(c):
    a = R.zero(); a[0] = c % p
    return a


def invsqrt(f):
    """f^(-1/2) for f(0) = 1 (Newton)"""
    g = const(1)
    for _ in range(4):
        g = mul(g, R.red(const(3) - mul(f, mul(g, g)))) * half % p
    return g


def tgrad(t, f):
    return R.red(sum(mul(t[k], R.d(f, k)) for k in range(3)))


def val0(f):
    return int(f[0]) % p


def d0(f, k):
    return int(R.d(f, k)[0]) % p


E1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
ntest, nok = 0, 0
for trial in range(6):
    Pv, Tv, u11, u12, u21 = [int(v) for v in rng.integers(1, 1000, 5)]
    chi = R.zero(); uu = [R.zero() for _ in range(3)]
    chi[R.idx[(0, 0, 1)]] = 1
    Hm = [[-Pv, -Tv, 1], [-Tv, Pv, 0], [1, 0, 0]]
    Um = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]
    uu[2][0] = 1
    for i in range(3):
        for j in range(3):
            uu[i][R.idx[E1[j]]] = Um[i][j] % p
            e = tuple(E1[i][k] + E1[j][k] for k in range(3))
            chi[R.idx[e]] = (chi[R.idx[e]] + Hm[i][j] * half) % p
    X0 = S.pack(chi, uu)
    assert not np.any(S.residual(X0)[rlev <= 2] % p)
    # stage 4 is affine in the levels 3, 4: solve jointly, random kernel element
    cols = np.nonzero(lev >= 3)[0]
    F0 = S.residual(X0) % p
    J = S.jacobian(X0)[:, cols]
    xs, Nn = solve_affine(J, (-F0) % p, p)
    assert xs is not None
    kk = rng.integers(0, p, Nn.shape[1])
    Xj = X0.copy(); Xj[cols] = (xs + Nn @ kk) % p
    res = S.residual(Xj) % p
    assert not np.any(res), 'not a stage-4 jet'
    chi, uu = S.fields(Xj)
    Bv = [R.d(chi, k) for k in range(3)]
    F = dot3(Bv, Bv)
    g = invsqrt(F)
    t = [mul(Bv[k], g) for k in range(3)]
    c = [tgrad(t, t[k]) for k in range(3)]                    # kappa n
    K2 = dot3(c, c)
    assert val0(K2) == 1 and [val0(q) for q in c] == [1, 0, 0]
    ik = invsqrt(K2)                                          # 1/kappa
    kappa = mul(K2, ik)
    n = [mul(c[k], ik) for k in range(3)]
    b = cross3(t, n)
    dc = [tgrad(t, c[k]) for k in range(3)]
    det = dot3(t, cross3(c, dc))
    tauf = mul(det, R.inverse(K2))
    Sg = [[(R.d(uu[i], j) + R.d(uu[j], i)) * half % p for j in range(3)] for i in range(3)]
    Sb = [R.red(sum(mul(Sg[i][j], b[j]) for j in range(3))) for i in range(3)]
    s2f = dot3(n, Sb)
    s1v, s2v, tau0 = u11 % p, (u12 + u21) * half % p, val0(tauf)
    assert val0(s2f) == s2v
    kp = val0(tgrad(t, kappa))
    lhs_c = val0(tgrad(t, R.red(tauf + s2f)))
    rhs_c = 2 * (Pv * s2v - Tv * s1v) % p
    gpsi = cross3(Bv, uu)
    Qm = [[d0(gpsi[i], j) for j in range(2)] for i in range(2)]
    Qf = [[(-Tv - tau0 - 2 * s2v) % p, (Pv + s1v) % p], [(Pv + s1v) % p, (Tv - tau0) % p]]
    # (e), (f): P, T, s1 as functions along the field line (Frenet fields of the congruence), B0 = 1 on the axis
    hs = [[R.d(Bv[i], j) for j in range(3)] for i in range(3)]
    hn = [R.red(sum(mul(hs[i][j], n[j]) for j in range(3))) for i in range(3)]
    Pf = R.red(-dot3(n, hn)); Tf = R.red(-dot3(b, hn))
    Sn = [R.red(sum(mul(Sg[i][j], n[j]) for j in range(3))) for i in range(3)]
    s1f = dot3(n, Sn)
    assert val0(Pf) == Pv % p and val0(Tf) == Tv % p and val0(s1f) == s1v
    lhs_e = val0(tgrad(t, R.red(Pf + s1f))); rhs_e = (-2 * s2v * (Tv - tau0)) % p
    lhs_f = val0(tgrad(t, R.red(Tf + s2f))); rhs_f = 2 * (Pv * s2v - tau0 * s1v) % p
    checks = dict(a=(tau0 == (-u12) % p), b=(kp == (-s1v) % p), c=(lhs_c == rhs_c), d=(Qm == Qf),
                  e=(lhs_e == rhs_e), f=(lhs_f == rhs_f))
    ntest += 1
    nok += all(checks.values())
    print('Part C, jet %d: (P,T,u11,u12,u21) = %s, strain (s1,s2) = (%d, %d/2):' % (trial, (Pv, Tv, u11, u12, u21), u11, u12 + u21), checks)
okC = (nok == ntest)
ok_all &= okC
print('ALL OK' if ok_all else 'FAILED')
