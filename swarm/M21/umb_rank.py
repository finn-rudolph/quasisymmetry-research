"""Generation dimensions at UMBILIC 3-jets (Hopf differential of the level surface zero at the base point:
B0 = e_z, H11 = H22, H12 = 0), exact mod p.  usage: umb_rank.py [nmax] [seed] [gens]"""
import sys
import numpy as np
from gen21 import *

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
gmax = int(sys.argv[3]) if len(sys.argv) > 3 else 3
p = P
rng = np.random.default_rng(seed)
S3 = Stage(3, p)
R = S3.R
a = int(rng.integers(2, p))
B0 = np.array([0, 0, 1]); u0 = np.array([a, 0, 1])


def umbilic_jet(rng, umb=True):
    def kc(L, k):
        if L != 2 or not umb:
            return rng.integers(0, p, k)
        return None
    # level 2 by hand: kernel basis, then constraints
    X = np.zeros(S3.nunk, dtype=np.int64)
    Xa = random_jet(S3, 1, rng, level1=(B0, u0))
    lev, rlev = S3.collev, S3.rowlev
    cols = np.nonzero(lev == 2)[0]; rows = np.nonzero(rlev <= 2)[0]
    J = S3.jacobian(Xa)[np.ix_(rows, cols)]
    K2 = nullspace(J, p)                      # level 2 is homogeneous
    def hopf(vec):
        Y = Xa.copy(); Y[cols] = vec
        chi, u = S3.fields(Y)
        h = hess(R, chi)
        return [(h[0][0][0] - h[1][1][0]) % p, h[0][1][0] % p]
    C = np.array([hopf(K2[:, j]) for j in range(K2.shape[1])]).T % p     # 2 x 7
    if umb:
        Nc = nullspace(C, p)
        c2 = Nc @ rng.integers(0, p, Nc.shape[1]) % p
    else:
        c2 = rng.integers(0, p, K2.shape[1])
    x2 = K2 @ c2 % p
    it = iter([x2])
    def kc2(L, k):
        return c2 if L == 2 else rng.integers(0, p, k)
    return random_jet(S3, 3, rng, level1=(B0, u0), kernel_coeffs=kc2)


for umb in (True, False):
    X3s = umbilic_jet(rng, umb)
    bd = base_data(S3, X3s)
    chi, u = S3.fields(X3s)
    h = hess(R, chi)
    print('umbilic' if umb else 'generic (normal form)', ' G0', bd['G0'], 'W0', bd['W0'], 'S0 nonzero', bool(np.any(bd['S0'])),
          'Hopf', (h[0][0][0] - h[1][1][0]) % p, h[0][1][0] % p)
    for n in range(4, nmax + 1):
        out = []
        for g in range(1, gmax + 1):
            S = Stage(n + g, p)
            d, tot = gen_kernel_dims(S, lift(S3, X3s, S), n, g)
            out.append(d)
        print('  n', n, 'surviving level-n dims after 1..%d generations:' % gmax, out, flush=True)
