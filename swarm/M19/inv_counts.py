"""M19: stellarator-symmetric (involution-invariant) counts for the Cartesian MHS one-system, exact mod p.

I = rotation by pi about the x-axis, I(x,y,z) = (x,-y,-z). Invariant jets: p(Ix) = p(x), B(Ix) = -I B(x), i.e. p and
B_y, B_z even, B_x odd in (y,z) [monomial x^a y^b z^c has parity (-1)^(b+c)]; profiles C, D arbitrary.
Then E1_y, E1_z are even, E1_x, E2, E3, Q and Phi are odd (their other parity parts vanish identically).
Base point B0 = e_z, g0 = e_x (allowed), c0 random. Prints per level: invariant top-block kernel/cokernel, invariant
genuine conditions (odd part of P_{L-4}), invariant transfer rank, and the elimination counts (conditions on the
invariant K0-jet, syzygy rows dropped) for stages K0+1..N.
usage: inv_counts.py K0 N [seed]"""
import sys
import time
from math import comb
import numpy as np
from cart import Cart, base_point, u0_of, rank, nullspace, solve_affine, hom, P

K0, N = int(sys.argv[1]), int(sys.argv[2])
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rng = np.random.default_rng(seed)
t0 = time.time()
S = Cart(N)
R = S.R
par = lambda m: (m[1] + m[2]) % 2          # 0 even, 1 odd


def col_ok(c):
    name, lev, comp, idx = c
    if name == 'p':
        return par(R.mons[idx]) == 0
    if name == 'B':
        return par(R.mons[idx]) == (1 if comp == 0 else 0)
    return True


def row_ok(r):
    name, lev, comp, idx = r
    if name == 'E1':
        return par(R.mons[idx]) == (1 if comp == 0 else 0)
    return par(R.mons[idx]) == 1           # E2, E3, Q odd


cok = np.array([col_ok(c) for c in S.cols])
rok = np.array([row_ok(r) for r in S.rows])
X, B0, g0, c0 = base_point(S, rng, B0=[0, 0, 1], g0=[1, 0, 0])
u0 = u0_of(B0, g0, c0)
# random invariant jet up to level K0 (levels >= 2); level 2 made a solution
lo = cok & (S.collev >= 2) & (S.collev <= K0)
X[lo] = rng.integers(0, P, lo.sum())
lc = np.nonzero(cok & (S.collev == 2))[0]
r2 = np.nonzero(rok & (S.rowlev == 2))[0]
Y = X.copy(); Y[lc] = 0
F0 = S.residual(Y)
Mb = np.zeros((len(r2), len(lc)), dtype=np.int64)
for j, c in enumerate(lc):
    Z = Y.copy(); Z[c] = 1
    Mb[:, j] = (S.residual(Z)[r2] - F0[r2]) % P
x, Kb = solve_affine(Mb, (-F0[r2]) % P)
X[lc] = (x + Kb @ rng.integers(0, P, Kb.shape[1])) % P
full = S.residual(X)
print(f"invariant jet: level-2 rows vanish {not full[S.rowlev <= 2].any()}; non-invariant row parts vanish "
      f"{not full[~rok].any()}", flush=True)
odd = lambda d: [j for j, m in enumerate(hom(d)) if par(m) == 1]
for L in range(3, N + 1):
    ri = np.nonzero(rok & (S.rowlev == L))[0]
    ci = np.nonzero(cok & (S.collev == L))[0]
    base = S.residual(X)
    T = np.zeros((len(ri), len(ci)), dtype=np.int64)
    for j, c in enumerate(ci):
        Z = X.copy(); Z[c] = (Z[c] + 1) % P
        T[:, j] = (S.residual(Z)[ri] - base[ri]) % P
    rt = rank(T)
    line = f"L={L}: inv top block {T.shape} kernel {len(ci) - rt} coker {len(ri) - rt}"
    if L >= 4:
        ng = len(odd(L - 4))
        # transfer: invariant K_{L-1} -> odd part of Ccal
        ri1 = np.nonzero(rok & (S.rowlev == L - 1))[0]
        ci1 = np.nonzero(cok & (S.collev == L - 1))[0]
        T1 = np.zeros((len(ri1), len(ci1)), dtype=np.int64)
        Bc = np.zeros((len(S.level_rows(L)), len(ci1)), dtype=np.int64)
        for j, c in enumerate(ci1):
            Z = X.copy(); Z[c] = (Z[c] + 1) % P
            rz = S.residual(Z)
            T1[:, j] = (rz[ri1] - base[ri1]) % P
            Bc[:, j] = (rz[S.level_rows(L)] - base[S.level_rows(L)]) % P
        Km = nullspace(T1)
        Cc = S.ccal_matrix(B0, u0, L)[odd(L - 4)]
        Tr = (Cc @ ((Bc @ Km) % P)) % P
        line += f"; genuine (odd P_{L - 4}) {ng}, inv transfer rank {rank(Tr)} from dim K {Km.shape[1]}"
    print(line + f"  ({time.time() - t0:.0f}s)", flush=True)
# elimination counts on the invariant K0-jet
keep = rok.copy()
for i, r in enumerate(S.rows):
    if r[0] == 'E1' and r[2] == 2 and R.mons[r[3]][2] >= 1:
        keep[i] = False
for Nst in range(K0 + 1, N + 1):
    rH = np.nonzero(keep & (S.rowlev > K0) & (S.rowlev <= Nst))[0]
    iH = np.nonzero(cok & (S.collev > K0) & (S.collev <= Nst))[0]
    Y = X.copy(); Y[S.collev > K0] = 0
    F0 = S.residual(Y)[rH]
    M = np.zeros((len(rH), len(iH)), dtype=np.int64)
    for j, c in enumerate(iH):
        Z = Y.copy(); Z[c] = 1
        M[:, j] = (S.residual(Z)[rH] - F0) % P
    rk = rank(M)
    print(f"stage {Nst}: invariant conditions on the {K0}-jet: {M.shape[0] - rk}  (M {M.shape}, rank {rk})  "
          f"({time.time() - t0:.0f}s)", flush=True)
