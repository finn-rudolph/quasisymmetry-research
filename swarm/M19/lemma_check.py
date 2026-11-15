"""M19 Lemma 1 (MHS analogue of M18's Lemma 1), exact checks mod p.

 (I1) series identity at random jets (no equations imposed):
      Q = -F div E1 - grad p.E1 + (C + F D) E2 + (C' + D + C/F + F D') E3            (through degree L-3)
 (I2) series identity at random jets:  Phi (manifest form) = Lap Q - 2 u.grad[(B.grad)E2 - B.curl E1]  (degree <= L-4)
 (I3) [Phi]_{L-4} does not depend on level-L unknowns (random jets; level-L perturbed)
 (S)  top block Sigma_L (depends on level-1 data only): kernel L+7, cokernel C(L-1,2)+C(L-2,2),
      Ccal Sigma_L = 0, Syz Sigma_L = 0, [Ccal; Syz] spans the left null space
 (Z)  at exact points X of Z_{L-1} (built level by level): [Phi]_{L-4}(X) = Ccal(N_L(X)), Syz(N_L(X)) = 0, and
      level L solvable  <=>  [Phi]_{L-4}(X) = 0 (both directions tested)
usage: lemma_check.py Lmax [seed]"""
import sys
import time
from math import comb
import numpy as np
from cart import Cart, base_point, u0_of, rank, nullspace, solve_affine, P

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = np.random.default_rng(seed)
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"  {name}: {'OK' if ok else 'FAIL'}", flush=True)


def low_degrees_equal(S, a, b, dmax):
    R = S.R
    sel = R.deg <= dmax
    return not ((a[sel] - b[sel]) % P).any()


t0 = time.time()
# ---------------- (I1), (I2), (I3) at random jets
for L in range(4, Lmax + 1):
    S = Cart(L)
    X = rng.integers(0, P, S.nunk).astype(np.int64)
    f = S.fields(X)
    i1 = low_degrees_equal(S, f['Q'], S.q_identity_rhs(X, f), L - 3)
    ph, pa = S.phi(X, f), S.phi_alt(X, f)
    i2 = low_degrees_equal(S, ph, pa, L - 4)
    Y = X.copy()
    lc = S.level_cols(L)
    Y[lc] = rng.integers(0, P, len(lc))
    i3 = low_degrees_equal(S, ph, S.phi(Y), L - 4)
    # sanity: Phi at degree L-4 does depend on level L-1
    Y = X.copy()
    lc = S.level_cols(L - 1)
    Y[lc] = rng.integers(0, P, len(lc))
    dep = not low_degrees_equal(S, ph, S.phi(Y), L - 4)
    print(f"L={L}: (I1) {i1}, (I2) {i2}, (I3) level-L independence {i3}, depends on level L-1 {dep}", flush=True)
    ok_all &= i1 and i2 and i3 and dep
print(f"identities done ({time.time() - t0:.0f}s)", flush=True)

# ---------------- (S) symbol at random level-1 data
S = Cart(Lmax)
X, B0, g0, c0 = base_point(S, rng)
u0 = u0_of(B0, g0, c0)
for L in range(2, Lmax + 1):
    Sig = S.block(X, L, L)
    k = Sig.shape[1] - rank(Sig)
    ck = Sig.shape[0] - rank(Sig)
    line = f"L={L}: Sigma {Sig.shape}, kernel {k} (L+7={L + 7}), coker {ck} ((L-2)^2={(L - 2) ** 2})"
    good = (k == L + 7) and (ck == (L - 2) ** 2)
    if L >= 4:
        Cc = S.ccal_matrix(B0, u0, L)
        Sy = S.syz_matrix(L)
        z1 = not ((Cc @ Sig) % P).any()
        z2 = not ((Sy @ Sig) % P).any()
        r = rank(np.vstack([Cc, Sy]))
        line += f"; Ccal*Sig=0 {z1}, Syz*Sig=0 {z2}, rank[Ccal;Syz] {r} (= coker {r == ck})"
        good &= z1 and z2 and r == ck and rank(Cc) == comb(L - 2, 2)
    elif L == 3:
        Sy = S.syz_matrix(L)
        z2 = not ((Sy @ Sig) % P).any()
        good &= z2 and rank(Sy) == ck
        line += f"; Syz*Sig=0 {z2}"
    print(line + (" OK" if good else " FAIL"), flush=True)
    ok_all &= good
print(f"symbol done ({time.time() - t0:.0f}s)", flush=True)


# ---------------- (Z) exact points of Z_{L-1}, level by level, with look-ahead on the kernel coordinates
def solve_level(S, X, L):
    """all solutions of the level-L equations given levels < L: (particular X, kernel basis in level-L cols)"""
    lc = S.level_cols(L)
    Y = X.copy()
    Y[lc] = 0
    N = S.residual(Y)[S.level_rows(L)]
    Sig = S.block(Y, L, L, base=S.residual(Y))
    x, K = solve_affine(Sig, (-N) % P)
    if x is None:
        return None, None
    Y[lc] = x
    return Y, K


def coker_basis(S, X, L):
    Sig = S.block(X, L, L)
    return nullspace(Sig.T % P).T      # rows annihilate im Sigma


def extend_lookahead(S, X, L, rng):
    """set level L so that level L+1 is solvable (if the level-L kernel can absorb the level-(L+1) conditions)"""
    Y, K = solve_level(S, X, L)
    if Y is None:
        return None
    lc = S.level_cols(L)
    W = coker_basis(S, Y, L + 1)
    r0 = S.residual(Y)[S.level_rows(L + 1)]
    A = np.zeros((len(r0), K.shape[1]), dtype=np.int64)
    for j in range(K.shape[1]):
        Z = Y.copy()
        Z[lc] = (Z[lc] + K[:, j]) % P
        A[:, j] = (S.residual(Z)[S.level_rows(L + 1)] - r0) % P
    WA, Wr = (W @ A) % P, (W @ r0) % P
    kap, Nk = solve_affine(WA, (-Wr) % P)
    if kap is None:
        return None
    if Nk.shape[1]:
        kap = (kap + Nk @ rng.integers(0, P, Nk.shape[1])) % P
    Y[lc] = (Y[lc] + K @ kap) % P
    return Y


Lz = min(Lmax, 8)
S = Cart(Lz)
X, B0, g0, c0 = base_point(S, rng)
u0 = u0_of(B0, g0, c0)
pts = {}
for L in range(2, Lz):
    Xn = extend_lookahead(S, X, L, rng)
    if Xn is None:
        print(f"Z: level {L}: look-ahead extension failed (kernel cannot absorb level {L + 1})", flush=True)
        break
    X = Xn
    pts[L] = X.copy()
    res = S.residual(X)
    okz = not res[S.rowlev <= L].any()
    print(f"Z: exact point of Z_{L} built (all rows of level <= {L} vanish: {okz})", flush=True)
    ok_all &= okz
for L in range(4, Lz + 1):
    if L - 1 not in pts:
        continue
    X = pts[L - 1].copy()
    X[S.collev >= L] = 0
    N = S.residual(X)[S.level_rows(L)]
    Cc = S.ccal_matrix(B0, u0, L)
    Sy = S.syz_matrix(L)
    lhs = S.deg_part(S.phi(X), L - 4)
    eq = not ((Cc @ N - lhs) % P).any()
    sz = not ((Sy @ N) % P).any()
    solv = solve_level(S, X, L)[0] is not None
    print(f"Z: L={L}: [Phi]_(L-4)(X) == Ccal(N_L(X)) {eq}; Syz(N_L)=0 {sz}; Phi=0 {not lhs.any()}; "
          f"level {L} solvable {solv}", flush=True)
    ok_all &= eq and sz and (solv == (not lhs.any()))
    # a point of Z_{L-1} with Phi != 0: perturb the level-(L-1) kernel coordinates randomly
    Y, K = solve_level(S, pts[L - 2] if L - 2 in pts else pts[L - 1], L - 1) if (L - 2) in pts else (None, None)
    if Y is not None:
        lc = S.level_cols(L - 1)
        Y[lc] = (Y[lc] + K @ rng.integers(0, P, K.shape[1])) % P
        Y[S.collev >= L] = 0
        N2 = S.residual(Y)[S.level_rows(L)]
        lhs2 = S.deg_part(S.phi(Y), L - 4)
        eq2 = not ((Cc @ N2 - lhs2) % P).any()
        solv2 = solve_level(S, Y, L)[0] is not None
        print(f"   random kernel point of Z_{L - 1}: identity {eq2}; Phi=0 {not lhs2.any()}; solvable {solv2}",
              flush=True)
        ok_all &= eq2 and (solv2 == (not lhs2.any()))
print(f"({time.time() - t0:.0f}s)")
print("ALL OK" if ok_all else "SOMETHING FAILED")
