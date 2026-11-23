"""Summary of the known fibre points of a monodromy run: pairwise separation (scaled norm), real points,
complex-conjugate pairs, magnitudes. usage: known_summary.py RUN_known.npy"""
import sys, numpy as np
K = np.load(sys.argv[1])
n = len(K)
def wn(a, b):
    return np.max(np.abs(a - b) / np.maximum(np.abs(b), 1.0))
sep = min(wn(K[i], K[j]) for i in range(n) for j in range(n) if i != j)
real = [i for i in range(n) if np.max(np.abs(K[i].imag)) < 1e-8 * max(1, np.max(np.abs(K[i])))]
conj = [(i, j) for i in range(n) for j in range(i + 1, n) if wn(np.conj(K[i]), K[j]) < 1e-6]
print('known points over h = 1: %d; smallest pairwise scaled distance %.2e' % (n, sep))
print('real points:', real, '; complex-conjugate pairs among the known:', conj)
for i in range(n):
    print('%2d  g = %s  s = %s  max|X| = %.1e' % (i, np.round(K[i][9], 4), np.round(K[i][10], 4), np.max(np.abs(K[i]))))
