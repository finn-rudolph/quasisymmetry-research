"""Referee of M79: facts about union_final.npy read by my own code: points sharing (g, s), conjugation closure,
real points and D_ell = {g (g - 4h + 4s) > 0} at h = 1.  (The closest pairs: ref_sample.txt.)  usage: ref_union_stats.py
"""
import numpy as np
from scipy.spatial import cKDTree
U = np.load('swarm/M79/scratch/union_final.npy')
sc = np.maximum(np.abs(U), 1.0)
G = U[:, 9:11]     # |g| < 55, |s| < 20: unscaled (g, s); a scaled copy x / max(|x|, 1) would collapse real points
T = cKDTree(np.column_stack([G.real, G.imag]))
for r in (1e-8, 1e-6, 1e-4):
    P = T.query_pairs(r=r * 60, output_type='ndarray')
    if len(P):
        d = np.max(np.abs(G[P[:, 0]] - G[P[:, 1]]) / np.maximum(np.abs(G[P[:, 0]]), 1.0), axis=1)
        P = P[d < r]
    print('pairs of union points whose (g, s) agree to %.0e (scaled max-norm): %d' % (r, len(P)))
Gc = np.conj(U[:, 9:11])
d, j = T.query(np.column_stack([Gc.real, Gc.imag]), k=1)
dm = np.max(np.abs(np.conj(U) - U[j]) / sc, axis=1)
print('conjugate of every point in the union (scaled max-norm < 1e-6): %d of %d' % (int(np.sum(dm < 1e-6)), len(U)))
real = np.max(np.abs(U.imag) / sc, axis=1) < 1e-8
g, s = U[:, 9].real, U[:, 10].real
dell = real & (g * (g - 4 + 4 * s) > 0)
near = (np.max(np.abs(U.imag) / sc, axis=1) >= 1e-8) & (np.max(np.abs(U.imag) / sc, axis=1) < 1e-4)
print('real points (|Im| / scale < 1e-8): %d; in D_ell: %d; nearly real (1e-8 .. 1e-4): %d' % (real.sum(), dell.sum(),
                                                                                            near.sum()))
print('smallest |g| %.2e, smallest |s| %.2e, largest |X| %.2e, largest |g| %.1f' % (
    np.abs(U[:, 9]).min(), np.abs(U[:, 10]).min(), np.abs(U).max(), np.abs(U[:, 9]).max()))
