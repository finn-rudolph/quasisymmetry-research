"""Second-generation image of the A-part junk J4 (f = w^n, u = (a z f_xx, a z f_xy, -a f_x) + stream correction
psi = c wb w^(n-1), c = -a n Q / (2 kappa)), exact mod p = 67108837 (i exists), normal form, random 3-jets.
T2(J4) is expressed, modulo the absorbed part (Lemma B functionals), in the monomials
z w^(n-3), z wb w^(n-4), z^2 w^(n-4), z wb^2 w^(n-5), z^2 wb w^(n-5), z^3 w^(n-5).
usage: iso4_fit.py [n] [seed]"""
import sys
from math import factorial
import numpy as np
from gen21 import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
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
Sm, Am = strain(R, u)
s_, t_ = int(Sm[0][0][0]), int(Sm[0][1][0])
Q = int((H[0][0] - H[1][1] + 2 * im * H[0][1]) % p)
kap = int((im * H[0][2] - H[1][2]) % p)
ikap = pow(kap, p - 2, p)


def mono(e):
    v = R.zero(); v[R.idx[e]] = 1; return v


def powr(f, m):
    out = R.zero(); out[0] = 1
    for _ in range(m):
        out = R.mul(out, f)
    return out


x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
w = R.red(x + im * y); wb = R.red(x - im * y)
f = powr(w, n)
cpsi = (-a * n) % p * Q % p * pow(2, p - 2, p) % p * ikap % p
psi = R.red(cpsi * R.mul(wb, powr(w, n - 1)) % p)
fx = R.d(f, 0)
k_u = [R.red(a * R.mul(z, R.d(fx, 0)) + R.d(psi, 1)), R.red(a * R.mul(z, R.d(fx, 1)) - R.d(psi, 0)), R.red(-a * fx)]
lev, rlev = S.collev, S.rowlev
J = S.jacobian(Xb)
v = S.pack(f, k_u)
assert not np.any((J @ v % p)[rlev == n]), 'not in the level-n kernel'
cn1 = np.nonzero(lev == n + 1)[0]; rn1 = np.nonzero(rlev == n + 1)[0]
rhs = (-(J[rn1] @ v)) % p
yv, _ = solve_affine(J[np.ix_(rn1, cn1)], rhs, p)
assert yv is not None, 'J4 is not junk'
vt = v.copy(); vt[cn1] = yv
dchi, du = S.fields(vt)
B = grad(R, chi); F = dot(R, B, B); gF = grad(R, F)
dF = R.red(2 * dot(R, B, grad(R, dchi)))
duF = R.red(dot(R, du, gF) + dot(R, u, grad(R, dF)))
m = n - 2
dPhi = deg_part(R, lap(R, duF), m)
mons = hom(m); idx = {e: i for i, e in enumerate(mons)}


def functional(poly):
    row = np.zeros(len(mons), dtype=np.int64)
    for e, c in poly.items():
        row[idx[e]] = c * factorial(e[0]) * factorial(e[1]) * factorial(e[2]) % p
    return row


rowsD = [functional({(e[0] + 1, e[1], e[2] + 1): a, (e[0], e[1], e[2] + 2): 1}) for e in hom(m - 2)]
rowsD += [functional({(e[0] + 2, e[1], e[2] + 1): 1, (e[0], e[1] + 2, e[2] + 1): 1, (e[0], e[1], e[2] + 3): 1}) for e in hom(m - 3)]
Dm = np.array(rowsD) % p
types = [(n - 3, 0, 1), (n - 4, 1, 1), (n - 4, 0, 2), (n - 5, 2, 1), (n - 5, 1, 2), (n - 5, 0, 3)]
cols = []
for (i_, j_, k_) in types:
    pol = R.mul(R.mul(powr(w, i_), powr(wb, j_)), powr(z, k_))
    cols.append(Dm @ deg_part(R, pol, m) % p)
A = np.array(cols).T % p
b = Dm @ dPhi % p
print('n', n, 'quotient dim', rank(Dm, p), 'rank of the 6 monomial types in the quotient', rank(A, p))
xsol, N = solve_affine(A, b, p)
print('  representable:', xsol is not None, ' kernel of types', None if N is None else N.shape[1])
if xsol is not None:
    names = ['z w^(n-3)', 'z wb w^(n-4)', 'z^2 w^(n-4)', 'z wb^2 w^(n-5)', 'z^2 wb w^(n-5)', 'z^3 w^(n-5)']
    for nm, c in zip(names, xsol):
        print('   coefficient of %-16s' % nm, int(c))
    # normalised: divide by n(n-1)(n-2) Q
    nn = n * (n - 1) * (n - 2) % p
    iq = pow(Q * nn % p, p - 2, p)
    print('  coefficients / (n(n-1)(n-2) Q):', [int(c * iq % p) for c in xsol])
    print('  a =', a, ' kappa =', kap, ' s+it =', (s_ + im * t_) % p, ' Q =', Q, ' i =', im)
if xsol is not None:
    n4 = n * (n - 1) * (n - 2) * (n - 3) % p
    beta_pred = 4 * a % p * n4 % p * Q % p * Q % p
    gamma_pred = 4 * im % p * a % p * n4 % p * Q % p * kap % p
    print('  CHECK beta = 4 a n(n-1)(n-2)(n-3) Q^2:', int(xsol[1]) == beta_pred,
          '  gamma = 4 i a n(n-1)(n-2)(n-3) Q kappa:', int(xsol[2]) == gamma_pred,
          '  higher types zero:', not np.any(xsol[3:]))
