"""G3 / (A3) in the pitch direction: screw-symmetric (helical) equilibria xi_c = (-y, x, c) with FINITE pitch c,
general profiles and Cauchy data (dhel.py, exact mod p).  For random data: rank M_6 (generic 163); then the
top-block accident along g_2 (one root of a degree-1 minor?), rank M_6 and P there, and Lambda along g_2 (dual).
usage: helacc.py nseeds [seed]
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from mlib import *
from dhel import dhel_seed

ns = int(sys.argv[1]); sd = int(sys.argv[2]) if len(sys.argv) > 2 else 21
rng = np.random.default_rng(sd); r = lambda: int(rng.integers(1, P))
N, n = 6, 10


def hbg(par, c0, nn=n):
    out, ok = dhel_seed(nn, *par, -2, (c0, 0))
    assert ok, 'helical equilibrium check failed'
    return full_bg({k: out[k].val() for k in out}, nn)


for s in range(ns):
    par = [r(), r(), [r() for _ in range(6)], [r() for _ in range(6)], [r() for _ in range(5)], [r() for _ in range(5)], r()]
    c0 = r()
    M, cols = M_of(hbg(par, c0), N)
    dg = coldeg(cols)
    K = nullspace(M)
    print(f'seed {s}: random helical jet (pitch c = {c0}): rank M_6 {M.shape[1] - len(K)}', flush=True)

    def Q_at(t):
        pp = [list(x) if isinstance(x, list) else x for x in par]; pp[3][2] = int(t) % P
        Mt, cl = M_of(hbg(pp, c0, 8), 4)
        return top_block(Mt, 4, cl)
    Qa, Qb, Qc = Q_at(0), Q_at(1), Q_at(2)
    aff = not np.any((Qc - 2 * Qb + Qa) % P)
    Q0, Q1 = Qa % P, (Qb - Qa) % P
    rk, pivc, _ = rref_mod_p(((Q0 + 777 * Q1) % P).copy())
    _, pivr, _ = rref_mod_p(((Q0 + 777 * Q1) % P)[:, pivc].T.copy())
    sub = lambda t: ((Q0 + t * Q1) % P)[np.ix_(pivr, pivc)]
    d0, d1, d2 = det_mod(sub(0)), det_mod(sub(1)), det_mod(sub(2))
    deg1 = (d2 - 2 * d1 + d0) % P == 0
    ts = (-d0) * inv_mod((d1 - d0) % P) % P
    rkz = rank((Q0 + ts * Q1) % P)
    print(f'   Q_4 affine in g_2: {aff}; minor degree <= 1: {deg1}; at root: rank Q_4 {rkz} (generic {rk})', flush=True)
    pp = [list(x) if isinstance(x, list) else x for x in par]; pp[3][2] = int(ts)
    M0, cols = M_of(hbg(pp, c0), N)
    K = nullspace(M0)
    proj = [rank(np.array([v[dg <= d] for v in K])) for d in range(N + 1)]
    rk0 = M0.shape[1] - len(K)
    print(f'   accident: rank M_6 {rk0}, kernel proj on deg<=K {proj}, P holds: {proj[0] == 0}', flush=True)
    a = [v for v in K if np.any(v[dg <= 5])][0]
    dp = [list(x) if isinstance(x, list) else x for x in pp]; dp[3][2] = (pp[3][2], 1)
    dd, ok = dhel_seed(n, *dp, -2, (c0, 0))
    _, M1, _ = dM_of(full_bg(dd, n), N)
    lam = rank(np.hstack([M0, (M1.dot(a) % P)[:, None]])) - rk0
    print(f'   Lambda(d/dg_2) != 0 (Prop C* (A4)): {lam == 1}', flush=True)
