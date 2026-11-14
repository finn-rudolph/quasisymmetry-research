"""Float check: P1's M_N (and its top block Q_N) at real GS jets; compare singular-value counts with the exact
mod-p rank at a rational point (sanity), then scan a real parameter for accidents (6th smallest s.v. of Q_4 -> 0).
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from fser import gs_seed_float, build_matrix_float
from rigid_rank import load_lin
from topblock import top_block

lin_fun, keys = load_lin()

def sv_top(par, N=4):
    bg = gs_seed_float(N + 4, *par)
    M, cols = build_matrix_float(bg, N, lin_fun, keys)
    Q = top_block(np.where(M != 0, 1, 0), N, cols)  # structure check only
    nc = len(cols)
    deg = np.array([sum(c) for c in cols] * 2)
    csel = np.nonzero(deg >= N - 1)[0]
    from rigid_rank import monos
    rdeg = []
    for m in range(6):
        dmax = N - 1 if m == 5 else N - 2
        rdeg += [(sum(mo), dmax) for mo in monos(dmax)]
    rsel = [i for i, (d, dm) in enumerate(rdeg) if d >= dm - 1]
    Qf = M[np.ix_(rsel, csel)]
    # column scaling for conditioning
    Qf = Qf / np.maximum(np.linalg.norm(Qf, axis=0), 1e-300)
    return np.linalg.svd(Qf, compute_uv=False)[::-1], M

if __name__ == '__main__':
    # sanity: seed A as GS data (Solovev): f = c3 + ... computed exactly in gs_seed __main__; here a quick float check
    par = (1.05, 0.3, [0.5, 0.3], [0.21, -0.198], [-1.3], [-0.7], 1.9)
    s, M = sv_top(par)
    print('smallest s.v. of Q_4:', np.array2string(s[:8], precision=2))
