"""Lines in the space of axisymmetric direction fields (M8): Btil = grad Psi x xi + F xi with
(Psi, F) = (Psi0, F0) + lam (Psi1, F1), Psi1, F1 supported in (u1, u2)-degree >= 2 (so Btil(0) is fixed and the strain
basis does not move).  F_A = content of the 472-minors of A_8, G = content of the 470-minors of A_8''.
Accidents (L3: codim 1 in Sym) divide both; Q = F_A / G is the hypersurface part of strain survival on the line.
usage: zline_sym.py seed [base: raxi|A]"""
import sys, time, json
import numpy as np
from sympy.polys.galoistools import gf_gcd, gf_quo, gf_rem, gf_factor, gf_degree
from sympy.polys.domains import ZZ
from zj import build, Layout, rank, split_strain, P, S3
from seeds import axi, random_axi, solovev, SEEDS, q
from zline import det_mod, interp, compress, roots_Fp

L = 8
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
base = sys.argv[2] if len(sys.argv) > 2 else 'raxi'
rng = np.random.default_rng(500 + seed)
lay = Layout(L)
deg = L + 1
X0, Z0 = '21/20', '3/10'
Psi0 = rng.integers(0, P, size=(deg + 1, deg + 1)).astype(np.int64)
Psi0[0, 0] = 0
F0 = rng.integers(0, P, size=(deg + 1, deg + 1)).astype(np.int64)
Psi1 = rng.integers(0, P, size=(deg + 1, deg + 1)).astype(np.int64)
F1 = rng.integers(0, P, size=(deg + 1, deg + 1)).astype(np.int64)
for arr in (Psi1, F1):
    for i in range(deg + 1):
        for j in range(deg + 1):
            if i + j < 2:
                arr[i, j] = 0
B0 = axi(L, X0, Z0, Psi0, F0)
B1 = axi(L, X0, Z0, Psi1, F1)          # linear in (Psi, F): Btil(Psi0 + lam Psi1, F0 + lam F1) = B0 + lam B1
assert all(int(b.a[0, 0, 0]) == 0 for b in B1)
M0, _ = build(B0, L, lay)
MD, _ = build([S3.const(0, L) for _ in range(3)], L, lay)
MB1, _ = build(B1, L, lay)
M1 = (MB1 - MD) % P
b0 = [int(b.a[0, 0, 0]) for b in B0]
A20, _, _ = split_strain(M0, lay, b0)
A21, _, _ = split_strain(M1, lay, b0)
t0 = time.time()


def content(X0m, X1m, label):
    r, r1 = rank(X0m), rank(X1m)
    npts = min(r, r1) + 3
    xs = list(range(1, npts + 1))
    polys = []
    for c in range(2):
        R = rng.integers(0, P, size=(r, X0m.shape[0])).astype(np.int64)
        C = rng.integers(0, P, size=(X0m.shape[1], r)).astype(np.int64)
        Y0, Y1 = compress(R, X0m, C), compress(R, X1m, C)
        f = interp(xs, [det_mod((Y0 + x * Y1) % P) for x in xs])
        assert len(f) - 1 <= min(r, r1)
        polys.append(f)
    g = gf_gcd(polys[0], polys[1], P, ZZ)
    print(f'{label}: rank {r}, rank of lam-part {r1}, compression degrees {[len(f) - 1 for f in polys]}, '
          f'content degree {len(g) - 1}  ({time.time() - t0:.0f}s)', flush=True)
    return g


FA = content(M0, M1, 'A_8')
G = content(A20, A21, "A_8''")
Q, rem = gf_quo(FA, G, P, ZZ), gf_rem(FA, G, P, ZZ)
print('G | F_A:', rem in ([], [0]), ' deg Q =', len(Q) - 1)
print('factors of F_A (deg, mult):', [(gf_degree(a), m) for a, m in gf_factor(FA, P, ZZ)[1]] if len(FA) > 1 else [])
print('factors of G   (deg, mult):', [(gf_degree(a), m) for a, m in gf_factor(G, P, ZZ)[1]] if len(G) > 1 else [])
json.dump({'FA': [int(c) for c in FA], 'G': [int(c) for c in G]}, open(f'swarm/M8/zline_sym_{seed}.json', 'w'))
for lam in roots_Fp(FA):
    M = (M0 + lam * M1) % P
    A2 = (A20 + lam * A21) % P
    rM, rA2 = rank(M), rank(A2)
    print(f'  root lam={lam}: rank A_8 {rM}, rank A_8\'\' {rA2}, rank O_2 {rM - rA2}', flush=True)
