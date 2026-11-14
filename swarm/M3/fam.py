"""Inspect P2's fourth-order family (nfp 2, cos(2phi) axis mode frozen): size of each toroidal harmonic j of
every coefficient block against eps, and the constants."""
import sys, pickle, numpy as np
sys.path.insert(0, 'swarm/P2')
fs = [('f05', 'swarm/P2/sol_f_N5_nf4_f05.pkl'), ('f1', 'swarm/P2/sol_f_N5_nf4.pkl'), ('f2', 'swarm/P2/sol_f_N5_nf4_f2.pkl')]
for tag, fn in fs:
    p = pickle.load(open(fn, 'rb'))
    eps = p['x'][0][0, 1, 0]
    print("== %s eps %.4f  G %s I %s iota %s pp %s" % (tag, eps, np.round(p['G'], 5), np.round(p['I'], 5),
          np.round(p['iota'], 5), np.round(p['pp'], 5)))
    for i, b in enumerate(p['B']):
        print("   B_%d j=0: %s" % (i + 1, np.round(b[:, 0], 5)))
    for key in ('x', 'beta'):
        for n, a in enumerate(p[key]):
            K = a.shape[1]
            norms = [np.linalg.norm(a[:, 0])] + [np.linalg.norm(a[:, 2 * j - 1:2 * j + 1]) for j in range(1, (K - 1) // 2 + 1)]
            print("   %s_%d |harm j|: %s" % (key, n, " ".join("%.2e" % v for v in norms)))
