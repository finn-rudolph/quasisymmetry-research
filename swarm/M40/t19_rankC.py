"""M40 t19: rank of C (odd rows against the 30 odd kernel coordinates) at RANDOM points of the coordinate space (not on
the variety), mod p and in float64 (fine at points of size 1): if it is 26, then rank C <= 26 is an identity (four
odd kernel directions never enter the linearised odd conditions), and Pi(y) = 0 <=> rank M(y) = 28."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_engine import Model, rref
from m40_float import FloatModel
for p in (32003, 65521):
    M = Model(p, 9, verbose=False)
    rng = np.random.default_rng(p)
    for hgs in [(1, 6, 1), (3, 5, 7), (2, -4, 0)]:
        B = M.build(*hgs, verbose=False)
        point = {n: int(v) for n, v in zip(B['names'], rng.integers(1, p, len(B['names'])))}
        mat = np.zeros((len(B['odd']), len(M.onames_all)), dtype=np.int64)
        for i, (st, mon, row) in enumerate(B['odd']):
            for n, f in row.items():
                v = f.subs(point); mat[i, M.onames_all.index(n)] = 0 if v.is_zero() else int(v.leading_coefficient())
        print('p = %d, (h,g,s) = %s, random point: rank C = %d, rank M = %d' % (p, hgs, len(rref(mat[:, :30], p)[1]), len(rref(mat, p)[1])))
F = FloatModel(9, verbose=False)
rng = np.random.default_rng(1)
for hgs in [(1.0, 6.0, 1.0), (0.7, -2.3, 0.4)]:
    e = rng.standard_normal(len(F.enames))
    X, c = F.jet(*hgs, e)
    Je, Mo, _ = F.linearise(X)
    sv = np.linalg.svd(Mo[:, :30], compute_uv=False); svM = np.linalg.svd(Mo, compute_uv=False)
    print('float64, %s, random point of size 1: singular values of C, last 4: %s; of M, last 2: %s' % (hgs, ' '.join('%.1e' % x for x in sv[-4:]), ' '.join('%.1e' % x for x in svM[-2:])))
