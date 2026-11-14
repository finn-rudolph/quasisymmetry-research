"""Scan one parameter of a random general GS jet over all of F_p (env P1_PRIME); N = 6.
Records rank of M_6, kernel projection, and invariants; flags P-failures (kernel with non-zero 0-jet).
usage: P1_PRIME=101 SEED=1 gs_scan.py slot idx     (slot/idx index into the parameter list
   [R0, Z0, fco(3), gco(3), pco(2), qco(2), f0]; idx ignored for scalar slots)
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gs_seed import gs_seed, P
from rigid_rank import load_lin, build_matrix, rref_mod_p

slot, idx = int(sys.argv[1]), int(sys.argv[2])
N = 6
lin_fun, keys = load_lin()
rng = np.random.default_rng(int(os.environ.get('SEED', '1')))
r = lambda: int(rng.integers(1, P))
base = [r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r()], [r(), r()], r()]
hist, flag = {}, []
for lam in range(P):
    par = [list(x) if isinstance(x, list) else x for x in base]
    if isinstance(par[slot], list):
        par[slot][idx] = lam
    else:
        par[slot] = lam
    try:
        bg = gs_seed(N + 4, *par)
    except (ZeroDivisionError, AssertionError):
        hist['fail'] = hist.get('fail', 0) + 1
        continue
    M, cols = build_matrix(bg, N, lin_fun, keys)
    nc = len(cols)
    deg = np.array([sum(c) for c in cols] * 2)
    order = np.argsort(-deg, kind='stable')
    rk, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(2 * nc)) - set(piv))
    fd = deg[order][free]
    proj = tuple(int(np.sum(fd <= K)) for K in range(N + 1))
    key = (rk, proj)
    hist[key] = hist.get(key, 0) + 1
    g = lambda k: int(bg[k].a[0, 0]) % P
    X = (2 * g('b') * g('P') + g('b') * g('b_p') - g('b_t') * g('w')) % P
    Y = (-g('b_t') * g('C')) % P
    xi2 = (g('E') * X * X + 2 * g('F') * X * Y + (g('b') + g('F') ** 2) * pow(g('E'), P - 2, P) * Y * Y) % P
    if rk != 163 or xi2 == 0:
        flag.append((lam, rk, proj, {k: g(k) for k in ('b', 'E', 'C', 'b_t')}, 'xi2', xi2))
print(f'p={P} seed={os.environ.get("SEED","1")} slot={slot} idx={idx}: histogram (rank, proj): {hist}')
for f in flag:
    print('  ', f)
