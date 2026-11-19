"""M44 corner: power-law solutions g = z^m of the order-3 system, scan of mu: third singular value of [R0|Ra2|Rc2|RP2]."""
import sys
import numpy as np, mpmath as mp
from flint import arb, ctx
import ord5_num as O
import ord5_search as S0  # noqa (sets arb mode) -- guarded by argv
mp.mp.dps = 60
m = mp.findroot(lambda t: 8 * t ** 3 - 13 * t ** 2 + 8 * t - 2, 0.7)
ma = arb(mp.nstr(m, 60))
f0, f1, f2, f3 = arb(1), -ma, ma * (ma + 1), -ma * (ma + 1) * (ma + 2)


def third(mu):
    mua = arb(mp.nstr(mp.mpf(mu), 40))
    kap = mua / (1 - ma)
    a1 = (3 * mua - 2 * kap) / 2
    c1 = (16 * kap - 2 * a1) / 3
    pt = (f0, f1, f2, f3, a1, c1, arb(0))
    M = S0.scaled(S0.M_float(pt, 11))
    # signed quantity: component of R0 orthogonal to span of the other columns, first non-degenerate row combination
    U, s, Vt = np.linalg.svd(M[:, 1:], full_matrices=True)
    perp = U[:, 2:].T @ M[:, 0]
    return np.linalg.svd(M, compute_uv=False), perp


for mu in np.linspace(-0.5, 1.5, 21):
    s, perp = third(mu)
    print(f'mu={mu:+.3f} s3={s[2]:.4e} s4={s[3]:.1e} |perp|={np.linalg.norm(perp):.4e} perp[:3]={np.array2string(perp[:3], precision=3)}')
