"""Unit test of build_matrix: M_N applied to v = s^j q(psi,t) e_comp versus direct series evaluation of L v."""
import numpy as np
from serp import Ser, P
from seed import solovev_seed
from rigid_rank import load_lin, build_matrix, SEEDS, ALPHA

N = 6
rng = np.random.default_rng(1)
lin_fun, keys = load_lin()
bg = solovev_seed(N + 4, *SEEDS['A'], verbose=False)
n = bg['E'].n
M, cols = build_matrix(bg, N, lin_fun, keys)
colidx = {c: i for i, c in enumerate(cols)}
coefs = lin_fun(bg)
# row bookkeeping identical to build_matrix
import itertools
def monos(D):
    return [m for d in range(D + 1) for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]
rowidx, nrow = {}, 0
for m in range(6):
    for mono in monos(N - 1 if m == 5 else N - 2):
        rowidx[(m, mono)] = nrow; nrow += 1
bad = 0
for trial in range(12):
    comp = trial % 2
    j = trial % 4
    d = N - j
    q = Ser.const(0, n)
    for a in range(d + 1):
        for c in range(d + 1 - a):
            q.a[a, c] = rng.integers(0, P)
    vec = np.zeros(2 * len(cols), dtype=np.int64)
    for a in range(d + 1):
        for c in range(d + 1 - a):
            vec[comp * len(cols) + colidx[(a, j, c)]] = q.a[a, c]
    out = np.zeros(nrow, dtype=object)
    Mv = (M.astype(object) @ vec.astype(object)) % P
    # direct
    direct = {}
    for (m, jn), cser in zip(keys, coefs):
        if (jn[0] == 'E') != (comp == 0):
            continue
        al = ALPHA[jn[1:]]
        if j < al[1]:
            continue
        fac = int(np.prod([j - r for r in range(al[1])])) if al[1] else 1
        dq = q
        for _ in range(al[0]): dq = dq.d(0)
        for _ in range(al[2]): dq = dq.d(1)
        term = cser * dq * fac
        key = (m, j - al[1])
        direct[key] = direct.get(key, Ser.const(0, n)) + term
    for (m, mono), r in rowidx.items():
        i, js, k = mono
        val = int(direct[(m, js)].a[i, k]) if (m, js) in direct else 0
        if (val - int(Mv[r])) % P:
            bad += 1
print('mismatches:', bad, 'of', 12 * nrow)
