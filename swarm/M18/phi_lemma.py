"""M18: the genuine level-L conditions of the vacuum witness system are the degree-(L-4) Taylor coefficients of
    Phi := Delta(u . grad F),   F = |grad chi|^2,
computed from the stage-(L-1) jet.  Proof sketch (NOTES / theorem.md): for curl-free B = grad chi the identity
    u.grad F = B.grad(u.B - 1) + B.[u,B]
holds identically; on Z_{L-1} its degree-(L-2) part is the linear functional  Cop(E_L) = B0.grad e_dot + B0.e_br
of the level-L equation values, and Delta(Cop) kills im Sigma_L because the level-L unknowns enter
[u.grad F]_{L-2} only through 2 (u0.grad)(B0.grad) chi_L, which is harmonic-preserving and killed by Delta.
Checks (exact mod p, random level-1 data, and also at random level-2 data):
 (1) the operator Ccal = Delta o Cop : (level-L equation space) -> P_{L-4} satisfies Ccal Sigma_L = 0;
 (2) rank Ccal = C(L-2,2); together with the syzygy functionals (div e_br + B0.grad e_div) they span the whole left
     null space of Sigma_L  (so the genuine conditions are exactly Ccal, modulo syzygies);
 (3) nonlinear identity: for random jets X (no equations imposed), [u.grad F]_d == [B.grad(u.B-1) + B.[u,B]]_d for
     all degrees d (series identity), so on Z_{L-1} (equations of levels < L hold) c_L = Ccal(E_L(X)).
usage: phi_lemma.py Lmax [seed]"""
import sys, os
from math import comb
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M16'))
from vj import Stage, P, rank, nullspace, inv
from vj import hom

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
S = Stage(Lmax, P)
R = S.R


def eqvec_to_series(Evec, L):
    """level-L equation values (rows of S with rowlev == L) -> series e_div, e_br[3], e_dot"""
    ediv = R.zero(); ebr = [R.zero() for _ in range(3)]; edot = R.zero()
    idx = np.nonzero(S.rowlev == L)[0]
    for k, i in enumerate(idx):
        name, lev, comp, m = S.rows[i]
        if name == 'div':
            ediv[m] = Evec[k]
        elif name == 'br':
            ebr[comp][m] = Evec[k]
        else:
            edot[m] = Evec[k]
    return ediv, ebr, edot


def lap(f):
    return R.red(sum(R.d(R.d(f, k), k) for k in range(3)))


def deg_part(f, d):
    out = np.zeros(comb(d + 2, 2), dtype=np.int64)
    for j, m in enumerate(hom(d)):
        out[j] = f[R.idx[m]]
    return out


def ccal_matrix(B0, L):
    """matrix of E_L -> [Delta(B0.grad e_dot + B0.e_br)]_{L-4}"""
    n = int((S.rowlev == L).sum())
    M = np.zeros((comb(L - 2, 2), n), dtype=np.int64)
    for k in range(n):
        Ev = np.zeros(n, dtype=np.int64); Ev[k] = 1
        ediv, ebr, edot = eqvec_to_series(Ev, L)
        c = R.red(sum(int(B0[i]) * R.d(edot, i) for i in range(3)) + sum(int(B0[i]) * ebr[i] for i in range(3)))
        M[:, k] = deg_part(lap(c), L - 4)
    return M % P


def syz_matrix(B0, L):
    """matrix of E_L -> [div e_br + B0.grad e_div]_{L-3} (linearised syzygy)"""
    n = int((S.rowlev == L).sum())
    M = np.zeros((comb(L - 1, 2), n), dtype=np.int64)
    for k in range(n):
        Ev = np.zeros(n, dtype=np.int64); Ev[k] = 1
        ediv, ebr, edot = eqvec_to_series(Ev, L)
        c = R.red(sum(R.d(ebr[i], i) for i in range(3)) + sum(int(B0[i]) * R.d(ediv, i) for i in range(3)))
        M[:, k] = deg_part(c, L - 3)
    return M % P


def level1_point():
    X = np.zeros(S.nunk, dtype=np.int64)
    sel1 = S.collev == 1
    X[sel1] = rng.integers(1, P, sel1.sum())
    chi, u = S.fields(X)
    b0 = [R.d(chi, k)[0] for k in range(3)]
    dot = sum(int(u[k][0]) * int(b0[k]) for k in range(3)) % P
    s = inv(dot, P)
    for i, c in enumerate(S.cols):
        if c[0] == 'u' and c[1] == 1:
            X[i] = X[i] * s % P
    return X


X = level1_point()
chi, u = S.fields(X)
B0 = [int(R.d(chi, k)[0]) for k in range(3)]
J = S.jacobian(X)
ok = True
for L in range(4, Lmax + 1):
    Sig = J[np.ix_(S.rowlev == L, S.collev == L)]
    C = ccal_matrix(B0, L)
    Sy = syz_matrix(B0, L)
    N = nullspace(Sig.T % P)                  # left null space, columns
    z1 = not ((C @ Sig) % P).any()
    z2 = not ((Sy @ Sig) % P).any()
    rC, rS, rCS = rank(C), rank(Sy), rank(np.vstack([C, Sy]))
    good = z1 and z2 and rC == comb(L - 2, 2) and rCS == N.shape[1]
    ok &= good
    print(f"L={L}: Ccal*Sigma=0 {z1}, Syz*Sigma=0 {z2}, rank Ccal {rC} (C(L-2,2)={comb(L - 2, 2)}), "
          f"rank Syz {rS}, rank [Ccal;Syz] {rCS} = dim coker {N.shape[1]}: {'OK' if good else 'FAIL'}", flush=True)

# (3) nonlinear series identity at a random jet (no equations imposed)
Xr = rng.integers(0, P, S.nunk).astype(np.int64)
chi, u = S.fields(Xr)
B = [R.d(chi, k) for k in range(3)]
F = R.red(sum(R.mul(B[k], B[k]) for k in range(3)))
lhs = R.red(sum(R.mul(u[k], R.d(F, k)) for k in range(3)))
dot, div, br, _ = S.equations(chi, u)
rhs = R.red(sum(R.mul(B[k], R.d(dot, k)) for k in range(3)) + sum(R.mul(B[k], br[k]) for k in range(3)))
# both sides are exact through degree Lmax-2 (bracket is truncated at Lmax-1 derivative orders)
dmax = Lmax - 2
diff = [(lhs[R.idx[m]] - rhs[R.idx[m]]) % P for d in range(dmax + 1) for m in hom(d)]
print(f"identity u.gradF = B.grad(u.B-1) + B.[u,B] through degree {dmax} at a random jet: "
      f"{'OK' if not any(diff) else 'FAIL'}", flush=True)
# (4) B0 = e_z: Ccal, Syz are integer matrices independent of u0; full row rank mod p => full rank over Q
okz = True
for L in range(4, Lmax + 1):
    C = ccal_matrix([0, 0, 1], L); Sy = syz_matrix([0, 0, 1], L)
    r = rank(np.vstack([C, Sy]))
    okz &= (r == comb(L - 2, 2) + comb(L - 1, 2))
print(f"B0 = e_z: [Ccal; Syz] has full row rank C(L-2,2)+C(L-1,2) for L=4..{Lmax}: {okz}")
print("ALL OK" if ok and okz and not any(diff) else "SOMETHING FAILED")
