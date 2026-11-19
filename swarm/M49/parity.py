"""M49: the sign symmetry p -> -p (M41) on the kernel basis: is N_e(-p) = (-1)^n_e N_e(p) for every entry
(N_e = g0^a (16h0+g0)^b * entry, n_e = its total degree)?  Tested at random points mod P."""
import json, os, random
import numpy as np
import m49lib
E = m49lib.Engine()
P = m49lib.P
meta = json.load(open(os.path.join(m49lib.RUNS, 'k5lex_meta.json')))
keys = list(meta['entries'])
rows = np.array([int(k.split(',')[0]) for k in keys]); cols = np.array([int(k.split(',')[1]) for k in keys])
par = np.array([(meta['entries'][k]['n'] + meta['entries'][k]['a'] + meta['entries'][k]['b']) % 2 for k in keys])
rnd = random.Random(5)
bad = 0
for _ in range(3):
    p = tuple(rnd.randrange(1, P) for _ in range(3))
    K1 = m49lib.k5_at(E, *p)[0][rows, cols]
    K2 = m49lib.k5_at(E, *[(P - x) % P for x in p])[0][rows, cols]
    exp = np.where(par == 0, K1, (P - K1) % P)
    bad += int((K2 != exp).sum())
print('entries with the wrong parity at 3 random points:', bad, 'of', 3 * len(keys))
