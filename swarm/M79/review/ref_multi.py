"""Referee of M79: how many points of the union were reached by two or more independent runs (each run: its own loop
set, seed and machine; its known set includes the conjugates it added).  A point reached by two runs has two
independent continuation chains from M65's jet; a path jump into another component would have to happen in both.
usage: ref_multi.py
"""
import os, json
import numpy as np
from scipy.spatial import cKDTree

S = 'swarm/M79/scratch'
RUNS = ['bfs_t1', 'bfsB', 'bfsC', 'bfsD', 'bfsE', 'cl/bfs_s11', 'cl/bfs_s12', 'cl/bfs_s13', 'cl/bfs_s14']
U = np.load(os.path.join(S, 'union_final.npy'))
sc = np.maximum(np.abs(U), 1.0)
T = cKDTree(np.column_stack([(U / sc).real, (U / sc).imag]))
cnt = np.zeros(len(U), dtype=int)
cl = np.zeros(len(U), dtype=int)
for r in RUNS:
    K = np.load(os.path.join(S, r, 'known.npy'))
    K = K[~np.any(K == 0, axis=1)]
    K = np.concatenate([K, np.conj(K)])
    sk = np.maximum(np.abs(K), 1.0)
    d, j = T.query(np.column_stack([(K / sk).real, (K / sk).imag]), k=1)
    dm = np.max(np.abs(K - U[j]) / sk, axis=1)
    hit = np.zeros(len(U), dtype=bool)
    hit[j[dm < 1e-6]] = True
    cnt += hit
    if r.startswith('cl/'):
        cl += hit
    print('%-12s %7d points (with conjugates) -> %7d union points' % (r, len(K), hit.sum()))
print('union %d points; reached by >= 2 runs: %d; by >= 3: %d; by >= 2 of the 4 cluster seeds: %d; by one run only: %d'
      % (len(U), np.sum(cnt >= 2), np.sum(cnt >= 3), np.sum(cl >= 2), np.sum(cnt == 1)))
