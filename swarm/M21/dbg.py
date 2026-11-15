import numpy as np
from gen21 import *
p = 67108837
rng = np.random.default_rng(0)
S3 = Stage(3, p); S = Stage(8, p)
Xa = random_jet(S3, 3, rng); Xb = random_jet(S3, 3, rng)
t = 57280852
Xc = (Xa + t * Xb) % p
Ja = S.jacobian(lift(S3, Xa, S)); Jb = S.jacobian(lift(S3, Xb, S)); Jc = S.jacobian(lift(S3, Xc, S))
print('linear?', not np.any((Ja + t * Jb % p - Jc) % p))
bad = np.argwhere((Ja + t * Jb % p - Jc) % p)
print(len(bad), bad[:5])
if len(bad):
    i, j = bad[0]
    print(S.rows[i], S.cols[j], Ja[i, j], Jb[i, j], Jc[i, j])
