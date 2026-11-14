"""Identify the chart settings of M2's saved jets (residual of the full chart system)."""
import sys, os, numpy as np, jax.numpy as jnp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M2'))
from m2lib import make_chart
M2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M2')
cases = [('fh_fs10_N10.npy', 10), ('pol_s9_N9.npy', 9), ('ts_t8a_N8.npy', 8), ('sym_N9.npy', 9), ('sym_N8.npy', 8)]
for f, N in cases:
    z = np.load(os.path.join(M2, f))
    for es in (1.0, None):
        for free in (False, True):
            S = make_chart(N, gauge='s', free=free, sfix=True, es=es)
            if S.ny != len(z):
                continue
            F = np.asarray(S.F(jnp.asarray(z)))
            print(f, N, 'es', es, 'free', free, 'ny', S.ny, '|F|=%.2e' % np.linalg.norm(F), flush=True)
