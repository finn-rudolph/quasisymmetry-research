"""Second-generation transfer T2 on the junk J_n as a matrix affine in the level-3 kernel coefficients (2-jet fixed):
T2(tau) = L . ( N2 Y + N3(tau) Jb ), L = left null space of [Sigma_{n+2} | N2 K_{n+1}].
Determinant polynomials of random 5x5 compressions along a random line, their gcd and factorisation (exact mod p).
usage: t2_line.py n [seed]"""
import sys
import numpy as np
import sympy as sp
from gen21 import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
p = P
S3 = Stage(3, p)
S = Stage(n + 2, p)
lev, rlev = S.collev, S.rowlev


def jet3(c3):
    """3-jet with the given level-3 kernel coefficients (levels 1,2 fixed by the rng state copy)"""
    r = np.random.default_rng(seed + 1000)
    return random_jet(S3, 3, r, kernel_coeffs=lambda L, k: (r.integers(0, p, k) if L == 2 else c3))


c3a = rng.integers(0, p, 8); c3b = rng.integers(0, p, 8)
Xa = lift(S3, jet3(c3a), S)
Xb = lift(S3, jet3((c3a + c3b) % p), S)
assert not np.any((Xa - Xb)[lev <= 2] % p)
Ja, Jb_ = S.jacobian(Xa), S.jacobian(Xb)
cn, cn1, cn2 = [np.nonzero(lev == n + k)[0] for k in range(3)]
rn, rn1, rn2 = [np.nonzero(rlev == n + k)[0] for k in range(3)]
Sig_n = Ja[np.ix_(rn, cn)]; Sig_n1 = Ja[np.ix_(rn1, cn1)]; Sig_n2 = Ja[np.ix_(rn2, cn2)]
N2_n = Ja[np.ix_(rn1, cn)]            # level n -> level n+1 rows (pairs with the 2-jet)
N2_n1 = Ja[np.ix_(rn2, cn1)]          # level n+1 -> level n+2 rows
N3a = Ja[np.ix_(rn2, cn)]; N3b = Jb_[np.ix_(rn2, cn)]   # level n -> level n+2 rows (pairs with the 3-jet)
assert not np.any((Ja[np.ix_(rn1, cn)] - Jb_[np.ix_(rn1, cn)]) % p)
Kn = nullspace(Sig_n, p)               # n+5
Kn1 = nullspace(Sig_n1, p)
# junk: k in K_n with N2 k in im Sigma_{n+1}
Lf = nullspace(Sig_n1.T.copy(), p).T   # left null space of Sigma_{n+1}
T1 = Lf @ N2_n % p @ Kn % p
Jc = nullspace(T1, p)
Jb = Kn @ Jc % p                        # junk basis (columns)
print('n', n, 'dim K_n', Kn.shape[1], 'junk', Jb.shape[1])
# responses
Y = np.zeros((len(cn1), Jb.shape[1]), dtype=np.int64)
for j in range(Jb.shape[1]):
    y, _ = solve_affine(Sig_n1, (-(N2_n @ Jb[:, j])) % p, p)
    assert y is not None
    Y[:, j] = y
A = np.hstack([Sig_n2, N2_n1 @ Kn1 % p])
L = nullspace(A.T.copy(), p).T
T2a = L @ ((N2_n1 @ Y + N3a @ Jb) % p) % p
T2b = L @ ((N2_n1 @ Y + N3b @ Jb) % p) % p
T2d = (T2b - T2a) % p
print('coker rows', L.shape[0], 'rank T2(0)', rank(T2a, p), 'rank T2(1)', rank(T2b, p), 'rank dT2', rank(T2d, p))
nz = np.nonzero(np.any(T2a % p, axis=1) | np.any(T2d % p, axis=1))[0]
print('nonzero rows of T2:', len(nz))
from flint import nmod_poly


def detmod(M, p):
    M = [[int(x) % p for x in row] for row in M]
    nn = len(M); d = 1
    for c in range(nn):
        piv = next((r for r in range(c, nn) if M[r][c]), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]; d = -d
        d = d * M[c][c] % p
        iv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, nn):
            if M[r][c]:
                f_ = M[r][c] * iv % p
                M[r] = [(a - f_ * b) % p for a, b in zip(M[r], M[c])]
    return d % p


def interp(pts, vals, p):
    res = nmod_poly([0], p)
    for i, (xi, yi) in enumerate(zip(pts, vals)):
        num = nmod_poly([1], p); den = 1
        for j, xj in enumerate(pts):
            if j != i:
                num = num * nmod_poly([(-xj) % p, 1], p); den = den * (xi - xj) % p
        res = res + num * (yi * pow(den, p - 2, p) % p)
    return res


def detpoly(C):
    M0 = C @ T2a % p; M1 = C @ T2d % p
    pts = list(range(7)); vals = []
    for t in pts:
        M = (M0 + t * M1) % p
        vals.append(detmod(M, p))
    return interp(pts, vals, p)


Ds = [detpoly(rng.integers(0, p, (Jb.shape[1], L.shape[0]))) for _ in range(3)]
g = Ds[0].gcd(Ds[1]).gcd(Ds[2])
print('deg of determinants', [d.degree() for d in Ds], 'gcd degree', g.degree())
print('factor pattern of D1:', [(f.degree(), m) for f, m in Ds[0].factor()[1]])
print('factor pattern of gcd:', [(f.degree(), m) for f, m in g.factor()[1]] if g.degree() > 0 else 'const')
# compare the root of the determinant with the root of W0(tau) = det(grad F, grad G, B)(0), affine in tau
r = Ds[0].roots()
print('root of det:', [int(x[0]) for x in r])
bda = base_data(S3, Xa[:S3.nunk]); bdb = base_data(S3, Xb[:S3.nunk])
Wa, Wb = bda['W0'], bdb['W0']
# W(tau) = Wa + tau (Wb - Wa) = 0
tw = (-Wa) * pow((Wb - Wa) % p, p - 2, p) % p
print('root of W0(tau):', tw, ' G0 (indep of tau):', bda['G0'], bdb['G0'])
