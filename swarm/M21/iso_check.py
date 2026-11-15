"""Exact check (mod p = 67108837, where i = sqrt(-1) exists) of the second-generation image of the isotropic stream
junk J1: psi = w^n, w = x + i y, in normal form:
    T2(J1) = -8 n(n-1)(n-2) Q kappa z w^(n-3)   mod P_{n-2}(x,y),   Q = H11 - H22 + 2 i H12,  kappa = i H13 - H23.
The response is obtained by solving the level-(n+1) block.  usage: iso_check.py [n] [seed]"""
import sys
import numpy as np
from gen21 import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
p = 67108837
rng = np.random.default_rng(seed)
im = next(r for r in range(2, p) if pow(r, (p - 1) // 2, p) == p - 1)
im = pow(im, (p - 1) // 4, p)
assert im * im % p == p - 1
S3 = Stage(3, p)
a = int(rng.integers(2, p))
X3 = random_jet(S3, 3, rng, level1=(np.array([0, 0, 1]), np.array([a, 0, 1])))
S = Stage(n + 2, p)
R = S.R
Xb = lift(S3, X3, S)
chi, u = S.fields(Xb)
hs = hess(R, chi)
H = np.array([[int(hs[i][j][0]) for j in range(3)] for i in range(3)])
Q = (H[0][0] - H[1][1] + 2 * im * H[0][1]) % p
kap = (im * H[0][2] - H[1][2]) % p


def mono(e):
    v = R.zero(); v[R.idx[e]] = 1; return v


def powr(f, m):
    out = R.zero(); out[0] = 1
    for _ in range(m):
        out = R.mul(out, f)
    return out


x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
w = R.red(x + im * y)
wn1 = powr(w, n - 1)
k_u = [R.red(im * n * wn1), R.red(-n * wn1), R.zero()]            # (psi_y, -psi_x, 0), psi = w^n
lev, rlev = S.collev, S.rowlev
J = S.jacobian(Xb)
v = S.pack(R.zero(), k_u)
assert not np.any((J @ v % p)[rlev == n]), 'not in the level-n kernel'
cn1 = np.nonzero(lev == n + 1)[0]; rn1 = np.nonzero(rlev == n + 1)[0]
rhs = (-(J[np.ix_(rn1, np.arange(S.nunk))] @ v)) % p
yv, _ = solve_affine(J[np.ix_(rn1, cn1)], rhs, p)
assert yv is not None, 'J1 is not junk?'
vt = v.copy(); vt[cn1] = yv
assert not np.any((J @ vt % p)[(rlev == n) | (rlev == n + 1)])
dchi, du = S.fields(vt)
B = grad(R, chi); F = dot(R, B, B); gF = grad(R, F)
dF = R.red(2 * dot(R, B, grad(R, dchi)))
duF = R.red(dot(R, du, gF) + dot(R, u, grad(R, dF)))
dPhi = deg_part(R, lap(R, duF), n - 2)
coef = (-8 * n * (n - 1) * (n - 2)) % p * Q % p * kap % p
pred = deg_part(R, R.red(coef * R.mul(z, powr(w, n - 3)) % p), n - 2)
diff = (dPhi - pred) % p
zdep = [j for j, m in enumerate(hom(n - 2)) if m[2] > 0]
print('n', n, 'Q', Q, 'kappa', kap, ' z-dependent part of T2(J1) equals -8 n(n-1)(n-2) Q kappa z w^(n-3):', not np.any(diff[zdep]))
# compare modulo im T_{n+2} = P(x,y) + span(zeta^(n-2), conj): apply the functionals of Lemma B
from math import factorial
m = n - 2
mons = hom(m); idx = {e: i for i, e in enumerate(mons)}


def functional(poly):
    row = np.zeros(len(mons), dtype=np.int64)
    for e, c in poly.items():
        row[idx[e]] = c * factorial(e[0]) * factorial(e[1]) * factorial(e[2]) % p
    return row


rowsD = [functional({(e[0] + 1, e[1], e[2] + 1): a, (e[0], e[1], e[2] + 2): 1}) for e in hom(m - 2)]
rowsD += [functional({(e[0] + 2, e[1], e[2] + 1): 1, (e[0], e[1] + 2, e[2] + 1): 1, (e[0], e[1], e[2] + 3): 1}) for e in hom(m - 3)]
Dm = np.array(rowsD) % p
print('  modulo the absorbed part (Lemma B functionals): T2(J1) == prediction:', not np.any(Dm @ diff % p),
      ' (prediction itself non-absorbed:', bool(np.any(Dm @ pred % p)), ')')
