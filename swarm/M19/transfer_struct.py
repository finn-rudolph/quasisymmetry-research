"""M19: structure of the transfer T_L : K_{L-1} -> P_{L-4} (exact mod p), normalised base point B0 = e_z, g0 = e_x
(F0 = 1, u0 = c0 e_z - e_y).  Level-2 data: a random point of Z_2, or a special one (see mode).
 (1) stream part: p^ = psi(x, y) in P_{L-1}(x,y) lies in K_{L-1}; claim T_L psi = (w.grad) Lap psi with
     w = e_z x grad(F + 2p)(0) = 2 e_z x grad P(0), P = p + |B|^2/2   (checked against the formula)
 (2) rank of T_L on all of K_{L-1}, and rank of d_z T_L (the part outside P_{L-4}(x,y))
 (3) the 'second transfer' of ker T_{L-1} (lifted through level L-1) into P_{L-4} / im T_L  (needs level-3 data)
usage: transfer_struct.py Lmax [seed] [mode]   mode: rand | kappa0 (grad P(0) parallel to B0) | strain0 (S_u(0)=0)"""
import sys
import time
from math import comb
import numpy as np
from cart import Cart, base_point, u0_of, rank, nullspace, solve_affine, inv, hom, P

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
mode = sys.argv[3] if len(sys.argv) > 3 else 'rand'
rng = np.random.default_rng(seed)
t0 = time.time()
S = Cart(Lmax)
R = S.R
X, B0, g0, c0 = base_point(S, rng, B0=[0, 0, 1], g0=[1, 0, 0])
u0 = u0_of(B0, g0, c0)


def solve_level(X, L, extra=None):
    """random solution of level L given lower levels; extra = (rows matrix A, rhs b) imposed on level-L cols"""
    lc = S.level_cols(L)
    Y = X.copy()
    Y[lc] = 0
    N = S.residual(Y)[S.level_rows(L)]
    Sig = S.block(Y, L, L)
    A, b = Sig, (-N) % P
    if extra is not None:
        A = np.vstack([A, extra[0]]) % P
        b = np.concatenate([b, extra[1]]) % P
    x, K = solve_affine(A, b)
    if x is None:
        return None
    Y[lc] = (x + K @ rng.integers(0, P, K.shape[1])) % P
    return Y


def level2_constraint(kind):
    """linear constraints on the level-2 columns realising a special 2-jet"""
    lc = S.level_cols(2)
    rows, rhs = [], []
    if kind == 'kappa0':
        # grad P(0) = grad p_2-part + B_1^T B0 ; with B0 = e_z: dP/dx = d(p)/dx at degree 1 ... impose x,y components = 0
        # grad P(0) = grad[p_2](0)?? no: grad P(0) = g0 + (grad B(0))^T B0 = e_x + (dB_z/dx, dB_z/dy, dB_z/dz)(0)
        for comp in (0, 1):
            r = np.zeros(len(lc), dtype=np.int64)
            for j, c in enumerate(lc):
                if S.cols[c][0] == 'B' and S.cols[c][2] == 2:
                    m = R.mons[S.cols[c][3]]
                    if m[comp] == 1:
                        r[j] = 1
            rows.append(r)
            rhs.append((-1 if comp == 0 else 0) % P)
    if kind == 'strain0':
        # S_u(0) = sym grad u_1 is affine in the level-2 columns: impose its 6 entries = 0
        Y0 = X.copy(); Y0[lc] = 0
        def su(Y):
            ff = S.fields(Y)
            g = [[int(R.d(ff['u'][i], j)[0]) for j in range(3)] for i in range(3)]
            return np.array([(g[i][j] + g[j][i]) % P for i in range(3) for j in range(i, 3)], dtype=np.int64)
        s0 = su(Y0)
        A = np.zeros((6, len(lc)), dtype=np.int64)
        for j, c in enumerate(lc):
            Y = Y0.copy(); Y[c] = 1
            A[:, j] = (su(Y) - s0) % P
        return A, (-s0) % P
    return np.array(rows) % P, np.array(rhs, dtype=np.int64) % P


X2 = solve_level(X, 2, level2_constraint(mode) if mode in ('kappa0', 'strain0') else None)
assert X2 is not None
X3 = solve_level(X2, 3)
f = S.fields(X3)
gF = [int(R.d(f['F'], k)[0]) for k in range(3)]
gPv = [(gF[k] + 2 * g0[k]) % P for k in range(3)]          # grad(F + 2p)(0)
w = [(-gPv[1]) % P, gPv[0] % P, 0]                          # e_z x grad(F+2p)
gu = [[int(R.d(f['u'][i], j)[0]) for j in range(3)] for i in range(3)]
strain = [[(gu[i][j] + gu[j][i]) * inv(2, P) % P for j in range(3)] for i in range(3)]
print(f"mode {mode}: c0={c0}, grad F(0)={gF}, G0={gF[2]}, w = e_z x grad(F+2p)(0) = {w}; S_u(0) nonzero: "
      f"{any(strain[i][j] for i in range(3) for j in range(3))}", flush=True)

prev = None
for L in range(4, Lmax + 1):
    Km = nullspace(S.block(X3, L - 1, L - 1))
    Bc = S.block(X3, L, L - 1)
    Cc = S.ccal_matrix(B0, u0, L)
    T = (Cc @ ((Bc @ Km) % P)) % P
    rT = rank(T)
    # (1) stream vectors
    lcm = S.level_cols(L - 1)
    ok_formula, nst = True, 0
    for m in hom(L - 1):
        if m[2] != 0:
            continue
        v = np.zeros(len(lcm), dtype=np.int64)
        for j, c in enumerate(lcm):
            if S.cols[c][0] == 'p' and S.cols[c][3] == R.idx[m]:
                v[j] = 1
        Sv = (S.block(X3, L - 1, L - 1) @ v) % P
        assert not Sv.any()
        Tv = (Cc @ ((Bc @ v) % P)) % P
        psi = R.zero(); psi[R.idx[m]] = 1
        lp = S.lap(psi)
        pred = S.red(sum(w[k] * R.d(lp, k) for k in range(3)))
        ok_formula &= not ((Tv - S.deg_part(pred, L - 4)) % P).any()
        nst += 1
    # (2) part outside P_{L-4}(x,y): apply d_z to the image
    Dz = np.zeros((comb(L - 3, 2), comb(L - 2, 2)), dtype=np.int64)
    for j, m in enumerate(hom(L - 4)):
        e = R.zero(); e[R.idx[m]] = 1
        Dz[:, j] = S.deg_part(R.d(e, 2), L - 5) if L >= 5 else 0
    rz = rank((Dz @ T) % P) if L >= 5 else 0
    # (u0.grad)(B0.grad) on the image: B0 = e_z, u0 = (u0x, u0y, u0z)
    ruB = -1
    if L >= 6:
        Q2 = np.zeros((comb(L - 4, 2), comb(L - 2, 2)), dtype=np.int64)
        for j, m in enumerate(hom(L - 4)):
            e = R.zero(); e[R.idx[m]] = 1
            dz = R.d(e, 2)
            v = S.red(sum(int(u0[k]) * R.d(dz, k) for k in range(3)))
            Q2[:, j] = S.deg_part(v, L - 6)
        ruB = rank((Q2 @ T) % P)
    line = (f"L={L}: dim K {Km.shape[1]}, rank T {rT} (L-1={L - 1}); stream formula (w.grad)Lap psi on {nst} psi: "
            f"{ok_formula}; rank d_z T = {rz}; rank (u0.grad)(B0.grad) T = {ruB}")
    print(line + f"  ({time.time() - t0:.0f}s)", flush=True)
