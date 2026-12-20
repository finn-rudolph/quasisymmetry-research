"""M300: timing and profile of engine A."""
import cProfile
import pstats
import sys
import time

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402
import pts  # noqa: E402
import search as S  # noqa: E402

z = pts.conic()[0]
w0 = S.to_k1([float(v) for v in z])
B, N = 1000, 20
Z = S.full(np.repeat(w0[None], B, axis=0) * (1 + 1e-3*np.random.default_rng(0).normal(size=(B, 8))))
t = time.time()
X, _, aux = eng.series_np(Z, N, want_xi=False)
t1 = time.time() - t
t = time.time()
X, xi, aux = eng.series_np(Z, N)
t2 = time.time() - t
print('B=%d N=%d: field recurrence %.2f s, with Xi %.2f s' % (B, N, t1, t2))
pr = cProfile.Profile()
pr.enable()
eng.series_np(Z, N)
pr.disable()
pstats.Stats(pr).sort_stats('tottime').print_stats(8)
