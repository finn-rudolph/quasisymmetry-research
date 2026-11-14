"""R2: (a) symbol of the bilinear vacuum system per level (exact mod p): kernel, rank, genuine cokernel
(= cokernel minus the C(L-1,2) syzygies div[u,B] + B(div u) = 0), at random level-1 data and at a seed's;
(b) linearised kernel at an exact axisymmetric seed: dimension of its projection onto the chi d-jets, compared with
L4's count of symmetric directions (2d+7).
usage: test2.py Lmax"""
import sys, time
from math import comb
import numpy as np
from vj import Stage, P, rank, nullspace
from seeds import axisym

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
t0 = time.time()
S = Stage(Lmax, P)
rng = np.random.default_rng(1)
_, Xs = axisym(Lmax, 1, ['1/3', '1/2', '-1/5', '1/7'], '3/2', '1/5', p=P, stage=S)
for name, X1 in (("random level-1 data", None), ("axisym seed level-1 data", Xs)):
    X = np.zeros(S.nunk, dtype=np.int64)
    sel1 = S.collev == 1
    X[sel1] = rng.integers(0, P, sel1.sum()) if X1 is None else X1[sel1]
    J = S.jacobian(X)
    out = []
    for L in range(1, Lmax + 1):
        A = J[np.ix_(S.rowlev == L, S.collev == L)]
        r = rank(A)
        n_eq, n_unk = A.shape
        syz = comb(L - 1, 2)
        out.append(f"L={L}: unk {n_unk} eq {n_eq} ker {n_unk - r} coker {n_eq - r} (syz {syz}, genuine {n_eq - r - syz})")
    print(name + ":\n  " + "\n  ".join(out), flush=True)
print(f"[{time.time() - t0:.0f}s]", flush=True)

# (b) linearised kernel at the seed, stage Lmax
J = S.jacobian(Xs)
r = rank(J)
print(f"\nseed stage {Lmax}: rank J = {r}, #eq = {S.neq}, #eq - C(L,3) = {S.neq - comb(Lmax, 3)}, kernel {S.nunk - r}",
      flush=True)
# order columns by DESCENDING level so free columns of level <= K give the projection dimension onto K-jets
order = np.argsort(-S.collev, kind='stable')
Kv = nullspace(J[:, order])
Kfull = np.zeros_like(Kv); Kfull[order] = Kv
chi_lev = S.collev[S.chi_cols]
proj_chi = []
proj_all = []
for d in range(1, Lmax + 1):
    sel = np.array(S.chi_cols)[chi_lev <= d]
    proj_chi.append(rank(Kfull[sel]))
    proj_all.append(rank(Kfull[S.collev <= d]))
print("dim of projection of ker onto chi d-jets, d=1..L:", proj_chi)
print("dim of projection of ker onto all level<=d unknowns:", proj_all)
print("L4 symmetric count 2d+7 (d>=2):", [2 * d + 7 for d in range(1, Lmax + 1)], f"[{time.time() - t0:.0f}s]")
