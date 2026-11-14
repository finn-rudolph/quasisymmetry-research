"""Full defect span at a grad P = 0 jet (M11): D_full = span{G(L) c : L in Sym, c in K0}, G = Schur complement of
the top block Q(L) in the bases adapted to Q(L_c) (K0 = ker Q(L_c), C = complement of im Q(L_c)).  Every defect of
an approximate kernel vector along a curve in Sym through L_c lies in D_full (Taylor coefficients of G(L(eps)) c(eps)).
im O = C-part of M0 (ker of the lower rows of M0) (obstructions of lower-degree near-solutions).
D_full cap im O = 0  =>  J_c locally regular (criterion LR, NOTES R4).  Exact mod p.
usage: gp0b.py seed npoints
"""
import sys, os
sys.path.insert(0, 'swarm/M6')
import numpy as np
from mlib import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 21
npts = int(sys.argv[2]) if len(sys.argv) > 2 else 12
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
n, N = 10, 6
mk = lambda: [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]
par = mk()


def vals(a, c):
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[2][1] = a
    pp[3][1] = c
    bg = gs_seed(4, *pp)
    return np.array([(2 * int(bg['P'].a[0, 0]) + int(bg['b_p'].a[0, 0])) % P, int(bg['b'].a[0, 1]) % P]), pp


v0, _ = vals(0, 0); v1, _ = vals(1, 0); v2, _ = vals(0, 1)
A = np.array([(v1 - v0) % P, (v2 - v0) % P]).T
di = inv_mod(int((A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]) % P))
rhs = (-v0) % P
aa = int((A[1, 1] * rhs[0] - A[0, 1] * rhs[1]) % P * di % P)
cc = int((-A[1, 0] * rhs[0] + A[0, 0] * rhs[1]) % P * di % P)
vv, par = vals(aa, cc)
assert not vv.any()
M0, cols = M_of(gs_seed(n, *par), N)
dg = coldeg(cols)
topc = np.nonzero(dg >= 5)[0]
Mr, _ = M_of(gs_seed(n, *mk()), N)
T = np.nonzero(np.any(Mr[:, topc] % P, axis=1))[0]
Lw = np.array([i for i in range(M0.shape[0]) if i not in set(T)])
assert not np.any(M0[np.ix_(Lw, topc)] % P)
Qc = M0[np.ix_(T, topc)] % P
K0 = nullspace(Qc)                       # rows
rQ = rank(Qc)
print(f'seed {seed}: top rows {len(T)}, top cols {len(topc)}, rank Q_c {rQ}, dim K0 {len(K0)}', flush=True)


def inv(Amat):
    m = Amat.shape[0]
    rk, piv, R = rref_mod_p(np.hstack([Amat % P, np.eye(m, dtype=np.int64)]))
    assert rk >= m and list(piv[:m]) == list(range(m)), 'singular'
    return R[:m, m:] % P


def complete(Bcols, dim):
    """extend the columns Bcols (dim x k, independent) to a basis with coordinate vectors."""
    cur = Bcols.copy() % P
    for e in range(dim):
        if cur.shape[1] == dim:
            break
        v = np.zeros((dim, 1), dtype=np.int64); v[e] = 1
        t = np.hstack([cur, v])
        if rank(t) > cur.shape[1]:
            cur = t
    return cur


# column basis V = [K0^c | K0]
Kc = complete(K0.T, len(topc))           # first: K0 then complement; reorder
V = np.hstack([Kc[:, len(K0):], K0.T]) % P
# row basis U = [im Qc | C]
rk, piv, _ = rref_mod_p(Qc.copy())
imQ = Qc[:, piv] % P
U = complete(imQ, len(T))
Ui = inv(U)
nc = len(topc) - len(K0)
assert nc == rQ


def mm(A, B):
    return (A % P).dot(B % P) % P


def schur(Q):
    Qt = mm(mm(Ui, Q), V)
    Q11, Q12 = Qt[:rQ, :nc], Qt[:rQ, nc:]
    Q21, Q22 = Qt[rQ:, :nc], Qt[rQ:, nc:]
    return (Q22 - mm(mm(Q21, inv(Q11)), Q12)) % P


G0 = schur(Qc)
assert not np.any(G0), 'G(L_c) != 0'
# im O in C-coordinates
KL = nullspace(M0[Lw] % P)               # rows: x with lower rows of M0 x = 0
Y = mm(M0[T], KL.T)
Oc = mm(Ui, Y)[rQ:]
dO = rank(Oc)
print(f'dim C = {len(T) - rQ}, dim im O (near-solution obstructions mod im Q_c) = {dO}', flush=True)
Dcols = []
for i in range(npts):
    Mi, _ = M_of(gs_seed(n, *mk()), N)
    Gi = schur(Mi[np.ix_(T, topc)])
    Dcols.append(Gi)
    D = np.hstack(Dcols) % P
    dD = rank(D)
    dDO = rank(np.hstack([D, Oc]))
    print(f'  {i + 1} points: rank G_i {rank(Gi)}, dim D_full {dD}, dim(D_full cap im O) = {dD + dO - dDO}', flush=True)
