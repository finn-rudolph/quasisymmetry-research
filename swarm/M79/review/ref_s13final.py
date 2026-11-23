"""Referee of M79: seed 13's final known set (ORBIT ended; swarm/M79/scratch/cl/final/bfs_s13/) against the union of
11:57: does it contain the 11:55 copy, and how many new distinct points does it add (with conjugates)?  The new points
were verified on the cluster when found (bfs.verify) but not re-verified here.  usage: ref_s13final.py
"""
import numpy as np
from scipy.spatial import cKDTree
U = np.load('swarm/M79/scratch/union_final.npy')
K = np.load('swarm/M79/scratch/cl/final/bfs_s13/known.npy')
z = np.any(K == 0, axis=1)
print('final s13: %d rows, %d with an exactly zero coordinate' % (len(K), z.sum()))
K = K[~z]
old = np.load('swarm/M79/scratch/cl/bfs_s13/known.npy')
ok = ~np.any(old == 0, axis=1)
Kf = np.load('swarm/M79/scratch/cl/final/bfs_s13/known.npy')
print('11:55 copy: of its %d non-zero rows, %d equal the final row at the same index; its %d zero rows are filled in '
      'the final file: %s' % (ok.sum(), int(np.sum(np.all(Kf[:len(old)][ok] == old[ok], axis=1))), (~ok).sum(),
                              bool(np.all(np.all(Kf[:len(old)][~ok] != 0, axis=1)))))
def key(X):
    s = np.maximum(np.abs(X), 1.0)
    return np.column_stack([(X / s).real, (X / s).imag])
T = cKDTree(key(U))
A = np.concatenate([K, np.conj(K)])
d, j = T.query(key(A), k=1)
dm = np.max(np.abs(A - U[j]) / np.maximum(np.abs(A), 1.0), axis=1)
new = A[dm >= 1e-6]
# distinct among the new ones
T2 = cKDTree(key(new))
pairs = T2.query_pairs(r=1e-5, output_type='ndarray')
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
if len(pairs):
    dd = np.max(np.abs(new[pairs[:, 0]] - new[pairs[:, 1]]) / np.maximum(np.abs(new[pairs[:, 0]]), 1.0), axis=1)
    pairs = pairs[dd < 1e-6]
n = len(new)
nc, _ = connected_components(coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])) if len(pairs) else ([], ([], [])), shape=(n, n)), directed=False)
print('final s13 with conjugates: %d rows; not in union_final: %d rows, %d distinct new points; union would be %d' % (
    len(A), n, nc, len(U) + nc))
