"""Check of the splitting  P_{n-2} >= A := P_{n-2}(x,y) + <zeta^(n-2), c.c.> + <z l^(n-3), z w^(n-3), c.c., Q z wb w^(n-4) + i kappa z^2 w^(n-4), c.c.>
(dim (n-1) + 2 + 5): A equals the span of the linearised level-(n+2) condition values on all kernel vectors of the
three-level block restricted to levels n, n+1 (i.e. on K_{n+1} and on J_n with its responses).  Exact mod p = 67108837,
normal form, random 3-jets.  For n = 8: A = A_14 in P_6 and the 14 conditions on the low jets are P_6 / A_14.
usage: split_check.py [n] [seed]"""
import sys
from math import comb
import numpy as np
from gen21 import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
p = 67108837
rng = np.random.default_rng(seed)
im = next(r for r in range(2, p) if pow(r, (p - 1) // 2, p) == p - 1)
im = pow(im, (p - 1) // 4, p)
S3 = Stage(3, p)
a = int(rng.integers(2, p))
X3 = random_jet(S3, 3, rng, level1=(np.array([0, 0, 1]), np.array([a, 0, 1])))
S = Stage(n + 2, p)
R = S.R
Xb = lift(S3, X3, S)
chi, u = S.fields(Xb)
hs = hess(R, chi)
H = np.array([[int(hs[i][j][0]) for j in range(3)] for i in range(3)])
Q = int((H[0][0] - H[1][1] + 2 * im * H[0][1]) % p)
Qb = int((H[0][0] - H[1][1] - 2 * im * H[0][1]) % p)
kap = int((im * H[0][2] - H[1][2]) % p)
kapb = int((-im * H[0][2] - H[1][2]) % p)
m = n - 2


def mono(e):
    v = R.zero(); v[R.idx[e]] = 1; return v


def powr(f, k):
    out = R.zero(); out[0] = 1
    for _ in range(k):
        out = R.mul(out, f)
    return out


x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
w = R.red(x + im * y); wb = R.red(x - im * y)
# c with c^2 = 1 + a^2 may not exist mod p: use the real basis of span(zeta^m, conj) = polynomials g(y, x - a z) harmonic
# instead: span(zeta^m, conj zeta^m) = {harmonic polynomials of degree m in (y, X), X = x - a z, w.r.t. d_y^2 + (1+a^2) d_X^2}
Xv = R.red(x - a * z)
c2 = (1 + a * a) % p
# harmonic in (y, X) with weight: g = sum_k g_k y^(m-k) X^k,  d_yy g + c2 d_XX g = 0  -> two solutions
def bpart(start):
    g = R.zero()
    coef = {start: 1}
    k = start
    # recursion: (m-k)(m-k-1) g_k + c2 (k+2)(k+1) g_{k+2} = 0
    while k + 2 <= m:
        coef[k + 2] = (-(m - k) * (m - k - 1) % p) * coef[k] % p * pow(c2 * (k + 2) * (k + 1) % p, p - 2, p) % p
        k += 2
    for k, cf in coef.items():
        g = R.red(g + cf * R.mul(powr(y, m - k), powr(Xv, k)) % p)
    return g
l = R.red(H[0][2] * x + H[1][2] * y)
gens = [bpart(0), bpart(1), R.mul(z, powr(l, m - 1)), R.mul(z, powr(w, m - 1)), R.mul(z, powr(wb, m - 1)),
        R.red(Q * R.mul(R.mul(z, wb), powr(w, m - 2)) + im * kap % p * R.mul(R.mul(z, z), powr(w, m - 2))),
        R.red(Qb * R.mul(R.mul(z, w), powr(wb, m - 2)) - im * kapb % p * R.mul(R.mul(z, z), powr(wb, m - 2)))]
rowsA = [deg_part(R, g, m) % p for g in gens]
for e in hom(m):
    if e[2] == 0:
        rowsA.append(deg_part(R, mono(e), m))
A = np.array(rowsA) % p
print('n', n, 'dim of explicit A:', rank(A, p), '(expected', (n - 1) + 2 + 5, ') in P_%d of dim' % m, comb(m + 2, 2))
# span of the level-(n+2) condition values on the block kernel directions
lev, rlev = S.collev, S.rowlev
J = S.jacobian(Xb)
cols = np.nonzero((lev >= n) & (lev <= n + 1))[0]
rows = np.nonzero((rlev >= n) & (rlev <= n + 1))[0]
N = nullspace(J[np.ix_(rows, cols)], p)
B = grad(R, chi); F = dot(R, B, B); gF = grad(R, F)
vals = []
for j in range(N.shape[1]):
    v = np.zeros(S.nunk, dtype=np.int64); v[cols] = N[:, j]
    dchi, du = S.fields(v)
    dF = R.red(2 * dot(R, B, grad(R, dchi)))
    duF = R.red(dot(R, du, gF) + dot(R, u, grad(R, dF)))
    vals.append(deg_part(R, lap(R, duF), m))
V = np.array(vals) % p
rV = rank(V, p)
print('  span of condition values on K_{n+1} + J_n(+responses): dim', rV, ' contained in A:', rank(np.vstack([A, V]), p) == rank(A, p),
      ' equal:', rV == rank(A, p))
print('  => remaining conditions on the lower jet: dim P_m / A =', comb(m + 2, 2) - rank(A, p))
