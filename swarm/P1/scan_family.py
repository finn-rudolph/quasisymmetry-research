"""Scan a one-parameter Solov'ev family over a small prime field: for which parameter values does ker M_6 have a
non-zero projection on low-degree jets (candidate flexible equilibria / bifurcation points)?
usage: P1_PRIME=101 scan_family.py param_name   (param in c1,c2,c3,c4,f0,R0,Z0); other parameters from seed A.
"""
import sys, time
import numpy as np
from serp import P
from rigid_rank import load_lin, build_matrix, rref_mod_p, SEEDS
from seed import solovev_seed

names = ['c1', 'c2', 'c3', 'c4', 'f0', 'R0', 'Z0']
which = sys.argv[1] if len(sys.argv) > 1 else 'f0'
base = list(SEEDS[sys.argv[2] if len(sys.argv) > 2 else 'A'])
N = 6
lin_fun, keys = load_lin()
t0 = time.time()
bad, fail, hist = [], [], {}
for lam in range(P):
    par = list(base)
    par[names.index(which)] = str(lam)
    try:
        bg = solovev_seed(N + 4, *par, verbose=False)
    except (ZeroDivisionError, AssertionError) as e:
        fail.append(lam)
        continue
    M, cols = build_matrix(bg, N, lin_fun, keys)
    nc = len(cols)
    deg = np.array([sum(c) for c in cols] * 2)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(2 * nc)) - set(piv))
    fd = deg[order][free]
    low = int(np.sum(fd <= N - 2))          # truly low-degree kernel (degree N-1 extras are symbol-type)
    nxt = int(np.sum(fd == N - 1))
    hist[(low, nxt)] = hist.get((low, nxt), 0) + 1
    if low:
        bad.append((lam, low, int(bg['C'].a[0, 0]), int(bg['b_t'].a[0, 0])))
print(f'p={P} param={which}: {P - len(fail)} seeds built, {len(fail)} construction failures; '
      f'histogram of (dim kernel on jets <= N-2, extra at degree N-1): {hist}; time {time.time() - t0:.0f}s')
print('non-rigid parameter values (lam, dim, C0, b_t0):', bad)
print('construction failures at lam =', fail[:20])
