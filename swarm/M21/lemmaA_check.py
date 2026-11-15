"""Exact (mod p) checks of the identities in Lemma A and A' for random polynomial data (no equations imposed):
(1) for harmonic chi and arbitrary u:  Delta(u.grad F) = 2 div(S grad F) + 4 h:(B.grad)S + 4 h:grad(e_br) - grad F.grad(e_div);
(2) div(S grad F) + 2 h:(B.grad)S = grad F . div S + 2 B<S,h> + 2 <S,h^2>   for any symmetric S (here S = sym grad u)."""
import numpy as np
from lib21 import *

p = P
rng = np.random.default_rng(3)
N = 7
R = Ring(N, p)
H_, hdeg, free = R.harmonic_basis()
chi = H_ @ rng.integers(0, p, H_.shape[1]) % p
chi[0] = 0
u = [rng.integers(0, p, R.n) for _ in range(3)]
for k in range(3):
    u[k][R.deg > N - 1] = 0
B = grad(R, chi); F = dot(R, B, B); gF = grad(R, F)
Sm, Am = strain(R, u)
h = hess(R, chi)
lhs = lap(R, dot(R, u, gF))
SgF = [R.red(sum(R.mul(Sm[i][j], gF[j]) for j in range(3))) for i in range(3)]
divSgF = R.red(sum(R.d(SgF[i], i) for i in range(3)))
hBS = R.zero()
for i in range(3):
    for j in range(3):
        hBS = R.red(hBS + R.mul(h[i][j], R.red(sum(R.mul(B[k], R.d(Sm[i][j], k)) for k in range(3)))))
ebr = []
for i in range(3):
    t = R.zero()
    for j in range(3):
        t = t + R.mul(R.d(B[i], j), u[j]) - R.mul(B[j], R.d(u[i], j))
    ebr.append(R.red(t))
ediv = R.red(sum(R.d(u[k], k) for k in range(3)))
hgebr = R.zero()
for i in range(3):
    for j in range(3):
        hgebr = R.red(hgebr + R.mul(h[i][j], R.d(ebr[j], i)))
rhs = R.red(2 * divSgF + 4 * hBS + 4 * hgebr - dot(R, gF, grad(R, ediv)))
ok = R.deg <= N - 4            # all products are exact below the truncation
print('Lemma A identity (degrees <= %d):' % (N - 4), not np.any((lhs - rhs)[ok] % p))
divS = [R.red(sum(R.d(Sm[i][j], i) for i in range(3))) for j in range(3)]
Sh = R.zero(); Sh2 = R.zero()
for i in range(3):
    for j in range(3):
        Sh = R.red(Sh + R.mul(Sm[i][j], h[i][j]))
        h2ij = R.red(sum(R.mul(h[i][k], h[k][j]) for k in range(3)))
        Sh2 = R.red(Sh2 + R.mul(Sm[i][j], h2ij))
rhs2 = R.red(dot(R, gF, divS) + 2 * dot(R, B, grad(R, Sh)) + 2 * Sh2)
print("Lemma A' (i) identity:", not np.any((divSgF + 2 * hBS - rhs2)[ok] % p))
