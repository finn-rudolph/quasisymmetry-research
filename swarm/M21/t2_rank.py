"""Second-generation transfer: for random 3-jets in Z_3 (exact mod p), dimension of the level-n kernel directions
surviving 1, 2, 3 generations.  usage: t2_rank.py [nmax] [seed] [gens]"""
import sys
import numpy as np
from gen21 import *

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
gmax = int(sys.argv[3]) if len(sys.argv) > 3 else 2
rng = np.random.default_rng(seed)
S3 = Stage(3, P)
X3s = random_jet(S3, 3, rng)
bd = base_data(S3, X3s)
print('G0', bd['G0'], 'W0', bd['W0'], 'S0 nonzero', bool(np.any(bd['S0'])))
for n in range(4, nmax + 1):
    for g in range(1, gmax + 1):
        S = Stage(n + g, P)
        X = lift(S3, X3s, S)
        d, tot = gen_kernel_dims(S, X, n, g)
        print('n', n, 'gens', g, ': surviving level-n kernel dim', d, '(of', n + 5, '), total block kernel', tot, flush=True)
