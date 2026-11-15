"""M19: transfer T_L : K_{L-1} -> (level-L genuine conditions), exact mod p.

K_{L-1} = kernel of the top block Sigma_{L-1} (depends on level-1 data), the coupling d(level-L rows)/d(level-(L-1) cols)
depends on levels <= 2 only (weight count), so T_L is computed at a Z_2 point (levels 1, 2; level-2 equations solved,
kernel coordinates random).  T_L = Ccal_L . Bcoup . K_{L-1}; also Syz_L . Bcoup . K_{L-1} (must vanish).
Prints rank T_L, dim K_{L-1}, number of genuine conditions C(L-2,2), and the excess C(L-2,2) - rank T_L.
usage: transfer.py Lmax [seed] [mode]   mode: rand (random level-1 data) | norm (B0=e_z, g0=e_x, random c0)"""
import sys
import time
from math import comb
import numpy as np
from cart import Cart, base_point, u0_of, rank, nullspace, solve_affine, P

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
mode = sys.argv[3] if len(sys.argv) > 3 else 'rand'
rng = np.random.default_rng(seed)
t0 = time.time()
S = Cart(Lmax)
if mode == 'norm':
    X, B0, g0, c0 = base_point(S, rng, B0=[0, 0, 1], g0=[1, 0, 0])
else:
    X, B0, g0, c0 = base_point(S, rng)
u0 = u0_of(B0, g0, c0)
# level 2: solve, random kernel coordinates
lc = S.level_cols(2)
N2 = S.residual(X)[S.level_rows(2)]
Sig2 = S.block(X, 2, 2)
x, K = solve_affine(Sig2, (-N2) % P)
X[lc] = (x + K @ rng.integers(0, P, K.shape[1])) % P
assert not S.residual(X)[S.rowlev <= 2].any()
f = S.fields(X)
G0 = int(S.adv(f['B'], f['F'])[0])
print(f"mode {mode}, seed {seed}: B0={B0}, g0={g0}, c0={c0}; G0 = B.grad F (0) = {G0}", flush=True)
tot = 0
for L in range(4, Lmax + 1):
    SigLm = S.block(X, L - 1, L - 1)
    Km = nullspace(SigLm)                       # columns in level-(L-1) cols
    Bc = S.block(X, L, L - 1)                   # level-L rows x level-(L-1) cols (affine for L >= 4)
    Cc = S.ccal_matrix(B0, u0, L)
    Sy = S.syz_matrix(L)
    T = (Cc @ ((Bc @ Km) % P)) % P
    Ts = (Sy @ ((Bc @ Km) % P)) % P
    r = rank(T)
    ng = comb(L - 2, 2)
    tot += ng - r
    print(f"L={L}: dim K_(L-1) {Km.shape[1]}, genuine {ng}, rank T_L {r}, excess {ng - r} (cumulative {tot}); "
          f"Syz.transfer = 0: {not Ts.any()}  ({time.time() - t0:.0f}s)", flush=True)
