"""Translation-invariant family (n, u independent of z) of non-Killing strong-QS pairs without |B| (M14).

Reduction (by hand, NOTES R4): with ubar = d_s, nbar = d_t (planar parts) and X(s,t) the planar map,
  X_t = T/h,  X_s = a T + b N,  T = (cos th, sin th), N = (-sin th, cos th),  h = 1/|nbar| > 1, g = sqrt(h^2 - 1),
  a = F(s) g(t) + G(t),  F' = c2 F^2 + c1 F + c0  (Riccati),  beta = 1/b, and the ODEs
  (1) (h^2 h' beta)' = c2 g' beta,  (2) ((g G)' h beta)' = c1 g' beta,  (3) ((G G' beta - beta'/beta^2) h)' = c0 g' beta,
  th_t = (F g' + G') beta,  th_s = (a th_t + b') h;   n = (X_t, g/h), u = (X_s, -F(s)).
This script builds everything as exact series mod p in (s, t) (axes 0, 1), integrates theta and X, and checks the
CARTESIAN equations |n|^2 = 1, S_u n = 0, div u = 0, [u, n] = 0 (z-derivatives zero) with d/dx, d/dy obtained from
the inverse Jacobian of X; then prints twist, kappa, div n and the strain at the base point.
usage: zfam.py M
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from tj import S3, P, inv_mod
from families import q

M = int(sys.argv[1]) if len(sys.argv) > 1 else 8
N = M + 3


def ser(c):
    return S3.const(q(c), N)


def integ(f, ax):
    """antiderivative along axis ax vanishing at 0."""
    a = np.zeros_like(f.a)
    n = f.n
    k = np.arange(1, n + 1, dtype=np.int64)
    inv = np.array([inv_mod(int(x)) for x in k], dtype=np.int64)
    sl_to = [slice(None)] * 3
    sl_from = [slice(None)] * 3
    sl_to[ax] = slice(1, n + 1)
    sl_from[ax] = slice(0, n)
    shape = [1, 1, 1]
    shape[ax] = n
    a[tuple(sl_to)] = f.a[tuple(sl_from)] * inv.reshape(shape) % P
    a[~S3.mask(n)] = 0
    return S3(a, n)


def dmask(d):
    i = np.arange(N + 1)
    return (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= d


def coeff1(f, k):
    return int(f.a[0, k, 0]) % P


def set1(f, k, v):
    f.a[0, k, 0] = v % P


# ---------------------------------------------------------------- ODE data (series in t = axis 1)
c0, c1, c2 = Fr(1, 3), Fr(-2, 5), Fr(1)
h0, h1 = Fr(5, 4), Fr(1, 2)          # g0 = 3/4
G0, G1 = Fr(1, 2), Fr(-1, 3)
b0, b1 = Fr(2), Fr(1, 7)             # beta = 1/b
t = S3.var(1, N)


def odes(h, G, be):
    g = (h * h - 1).sqrt(q(Fr(3, 4)))
    hp, Gp, bp = h.d(1), G.d(1), be.d(1)
    gp = g.d(1)
    E1 = (h * h * hp * be).d(1) - gp * be * q(c2)
    E2 = ((g * G).d(1) * h * be).d(1) - gp * be * q(c1)
    E3 = ((G * Gp * be - bp * (be * be).inv()) * h).d(1) - gp * be * q(c0)
    return E1, E2, E3, g


h = ser(h0) + t * q(h1)
G = ser(G0) + t * q(G1)
be = ser(Fr(1) / b0) + t * q(-b1 / b0 ** 2)
for k in range(0, N - 1):           # degree-k equations fix the degree k+2 coefficients
    E = odes(h, G, be)[:3]
    r = np.array([coeff1(e, k) for e in E], dtype=np.int64)
    A = np.zeros((3, 3), dtype=np.int64)
    for j, f in enumerate([h, G, be]):
        old = coeff1(f, k + 2)
        set1(f, k + 2, old + 1)
        Ej = odes(h, G, be)[:3]
        A[:, j] = [(coeff1(e, k) - r[i]) % P for i, e in enumerate(Ej)]
        set1(f, k + 2, old)
    # solve A x = -r mod P (3x3)
    from tj import solve_affine
    x, rk, nf = solve_affine(A, (-r) % P, np.random.default_rng(0), particular_only=True)
    assert x is not None and rk == 3, (k, rk)
    for j, f in enumerate([h, G, be]):
        set1(f, k + 2, coeff1(f, k + 2) + int(x[j]))
E1, E2, E3, g = odes(h, G, be)
print('ODE residual nonzero coeffs (deg <= N-2):',
      [int(np.count_nonzero([coeff1(e, k) for k in range(N - 1)])) for e in (E1, E2, E3)])

# ---------------------------------------------------------------- Riccati in s (axis 0)
s = S3.var(0, N)
F = ser(Fr(1, 2))
for _ in range(N + 2):
    F = ser(Fr(1, 2)) + integ(F * F * q(c2) + F * q(c1) + q(c0), 0)
print('Riccati residual zero:', not np.any((F.d(0) - (F * F * q(c2) + F * q(c1) + q(c0))).a[:N, 0, 0]))

b = be.inv()
a = F * g + G
tht = (F * g.d(1) + G.d(1)) * be
ths = (a * tht + b.d(1)) * h
# theta(s,t) = int_0^s ths(s',0) ds' + int_0^t tht(s,t') dt'
ths0 = S3(ths.a.copy(), N)
ths0.a[:, 1:, :] = 0
th = integ(ths0, 0) + integ(tht, 1)
dth_s = th.d(0) - ths
print('theta_s consistent to degree', N - 3, ':', not np.any(dth_s.a[dmask(N - 3)]))
sn, cs = __import__('families').sin_cos_series(th, N)
T = [cs, sn]
Nv = [(-1) * sn, cs]
hinv = h.inv()
Xt = [T[0] * hinv, T[1] * hinv]
Xs = [a * T[0] + b * Nv[0], a * T[1] + b * Nv[1]]
X = []
for i in range(2):
    Xs0 = S3(Xs[i].a.copy(), N)
    Xs0.a[:, 1:, :] = 0
    X.append(integ(Xs0, 0) + integ(Xt[i], 1))
for i in range(2):
    m1 = X[i].d(0) - Xs[i]
    m2 = X[i].d(1) - Xt[i]
    ok1 = not np.any(m1.a[dmask(N - 3)])
    ok2 = not np.any(m2.a[dmask(N - 3)])
    print(f'X_{i}: X_s consistent {ok1}, X_t consistent {ok2}')

# ---------------------------------------------------------------- Cartesian equations
u = [Xs[0], Xs[1], (-1) * F]
n = [Xt[0], Xt[1], g * hinv]
det = Xs[0] * Xt[1] - Xs[1] * Xt[0]
dinv = det.inv()


def dx(f):
    return (X[1].d(1) * f.d(0) - X[1].d(0) * f.d(1)) * dinv


def dy(f):
    return ((-1) * X[0].d(1) * f.d(0) + X[0].d(0) * f.d(1)) * dinv


def grad(f):
    return [dx(f), dy(f), S3.const(0, N)]


du = [grad(c) for c in u]      # du[i][j] = d_j u_i
dn = [grad(c) for c in n]
Ea = n[0] * n[0] + n[1] * n[1] + n[2] * n[2] - 1
H2 = inv_mod(2)
Eb = [sum(((du[i][j] + du[j][i]) * n[j] for j in range(3)), S3.const(0, N)) * H2 for i in range(3)]
Ec = du[0][0] + du[1][1] + du[2][2]
Ed = [sum((u[j] * dn[i][j] - n[j] * du[i][j] for j in range(3)), S3.const(0, N)) for i in range(3)]
mk = dmask(N - 4)
print('Cartesian residuals zero to degree', N - 4, ':',
      'Ea', not np.any(Ea.a[mk]), 'Eb', [not np.any(e.a[mk]) for e in Eb], 'Ec', not np.any(Ec.a[mk]),
      'Ed', [not np.any(e.a[mk]) for e in Ed])
# invariants at the base point
D0 = [[int(dn[i][j].a[0, 0, 0]) for j in range(3)] for i in range(3)]
n0 = [int(c.a[0, 0, 0]) for c in n]
curl = [D0[2][1] - D0[1][2], D0[0][2] - D0[2][0], D0[1][0] - D0[0][1]]
tw = sum(n0[i] * curl[i] for i in range(3)) % P
kap = [sum(n0[j] * D0[i][j] for j in range(3)) % P for i in range(3)]
dv = (D0[0][0] + D0[1][1]) % P
S0 = [[(int(du[i][j].a[0, 0, 0]) + int(du[j][i].a[0, 0, 0])) * H2 % P for j in range(3)] for i in range(3)]
print('twist', tw, ' kappa', kap, ' div n', dv)
print('strain S_u at base point (mod p):', S0)
print('S_u nonzero:', any(any(v for v in row) for row in S0))
