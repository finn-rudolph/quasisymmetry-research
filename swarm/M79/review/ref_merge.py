"""Referee of M79: independent recount of the union (not merge.py): the same input sets as final.sh, rows with an
exactly zero coordinate dropped, conjugates added, points identified by single-linkage at a scaled max-norm distance
(scale max(|x|, 1) per coordinate, as M79) below THR, for several THR; then comparison with scratch/union_final.npy,
conjugation closure, real points and D_ell = {g (g - 4h + 4s) > 0} at h = 1.
usage: ref_merge.py
"""
import os, sys, json
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

S = 'swarm/M79/scratch'
SETS = ['bfs_t1', 'bfsB', 'bfsC', 'bfsD', 'bfsE', 'cl/bfs_s11', 'cl/bfs_s12', 'cl/bfs_s13', 'cl/bfs_s14',
        'probe_B1.npy', 'probe_B2.npy', 'probe_P3.npy', 'probe_P4.npy']


def load():
    out = []
    for s in SETS:
        p = os.path.join(S, s)
        K = np.load(os.path.join(p, 'known.npy')) if os.path.isdir(p) else np.load(p)
        z = np.any(K == 0, axis=1)
        print('%-14s %7d rows, %4d with an exactly zero coordinate' % (s, len(K), z.sum()))
        out.append(K[~z])
    d = json.load(open('swarm/M79/prior/mono_run1_known.json'))
    K = np.array(d['re']) + 1j * np.array(d['im'])
    print('%-14s %7d rows' % ('prior', len(K)))
    out.append(K)
    return out


def cluster(X, thr):
    """single-linkage classes at scaled max-norm distance < thr (scale max(|x|, 1) per coordinate of the first point
    of a pair); candidate pairs from a KD-tree on (g, s) scaled the same way (a pair closer than thr in the max-norm
    is closer than 2 thr there, up to the scale mismatch, so the radius 3 thr is generous), then checked exactly"""
    sc = np.maximum(np.abs(X), 1.0)
    G = X[:, 9:11] / sc[:, 9:11]
    T = cKDTree(np.column_stack([G.real, G.imag]))
    pairs = T.query_pairs(r=3 * thr, output_type='ndarray')
    if len(pairs):
        d = np.max(np.abs(X[pairs[:, 0]] - X[pairs[:, 1]]) / sc[pairs[:, 0]], axis=1)
        keep = pairs[d < thr]
    else:
        keep = pairs
    n = len(X)
    G = coo_matrix((np.ones(len(keep)), (keep[:, 0], keep[:, 1])) if len(keep) else ([], ([], [])), shape=(n, n))
    nc, lab = connected_components(G, directed=False)
    return nc, lab


def main():
    sets = load()
    X = np.concatenate(sets)
    print('all rows: %d; with conjugates: %d' % (len(X), 2 * len(X)))
    X2 = np.concatenate([X, np.conj(X)])
    for thr in (1e-9, 1e-6, 1e-4, 1e-3):
        nc, lab = cluster(X2, thr)
        print('distinct points at identification threshold %.0e: %d' % (thr, nc))
    nc, lab = cluster(X2, 1e-6)
    first = np.unique(lab, return_index=True)[1]
    V = X2[first]
    U = np.load(os.path.join(S, 'union_final.npy'))
    # compare with M79's union: every point of each within 1e-6 of a point of the other
    for name, A, B in (('mine in union_final', V, U), ('union_final in mine', U, V)):
        sc = np.maximum(np.abs(B), 1.0)
        T = cKDTree(np.column_stack([(B / sc).real, (B / sc).imag]))
        sa = np.maximum(np.abs(A), 1.0)
        d, j = T.query(np.column_stack([(A / sa).real, (A / sa).imag]), k=1)
        dm = np.max(np.abs(A - B[j]) / sa, axis=1)
        print('%s: %d of %d found within 1e-6 (largest nearest distance %.1e)' % (name, int(np.sum(dm < 1e-6)), len(A),
                                                                                    dm.max()))
    # nearest-neighbour distances in the union (scaled max-norm), from the 4 nearest neighbours in the scaled
    # Euclidean metric (a pair closer than d in the max-norm is closer than d sqrt(22) there)
    sc = np.maximum(np.abs(U), 1.0)
    T = cKDTree(np.column_stack([(U / sc).real, (U / sc).imag]))
    dd, jj = T.query(np.column_stack([(U / sc).real, (U / sc).imag]), k=5)
    best = np.full(len(U), np.inf)
    for k in range(1, 5):
        j = jj[:, k]
        d = np.max(np.abs(U - U[j]) / np.maximum(sc, sc[j]), axis=1)
        best = np.minimum(best, d)
    o = np.argsort(best)
    print('closest points in union_final (scaled max-norm): %s' % ', '.join('%.2e (%d)' % (best[k], k) for k in o[:6]))
    print('points with a neighbour closer than 1e-2: %d; closer than 1e-3: %d' % (int(np.sum(best < 1e-2)),
                                                                              int(np.sum(best < 1e-3))))
    gs = U[:, 9:11]
    sg = np.maximum(np.abs(gs), 1.0)
    T3 = cKDTree(np.column_stack([(gs / sg).real, (gs / sg).imag]))
    pr = T3.query_pairs(r=1e-6 * 3, output_type='ndarray')
    print('pairs of union points with the same (g, s) to 1e-6 (scaled): %d' % len(pr))
    # conjugation closure, reals, D_ell
    Uc = np.conj(U)
    dd, j = T.query(np.column_stack([(Uc / sc).real, (Uc / sc).imag]), k=1)
    dm = np.max(np.abs(Uc - U[j]) / sc, axis=1)
    print('conjugates found in the union: %d of %d' % (int(np.sum(dm < 1e-6)), len(U)))
    real = np.max(np.abs(U.imag) / sc, axis=1) < 1e-8
    g, s = U[:, 9].real, U[:, 10].real
    dell = real & (g * (g - 4 + 4 * s) > 0)
    print('real points: %d; in D_ell: %d; near-real (|Im| / scale in [1e-8, 1e-5]): %d' % (
        real.sum(), dell.sum(), int(np.sum((np.max(np.abs(U.imag) / sc, axis=1) >= 1e-8) &
                                           (np.max(np.abs(U.imag) / sc, axis=1) < 1e-5)))))
    print('smallest |g| %.2e, smallest |s| %.2e, largest |X| %.2e' % (np.abs(U[:, 9]).min(), np.abs(U[:, 10]).min(),
                                                                      np.abs(U).max()))


if __name__ == '__main__':
    main()
