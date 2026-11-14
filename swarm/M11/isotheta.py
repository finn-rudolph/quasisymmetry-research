"""Is the isodynamic-type point b_t = b_tt = 0 (M6 R4/R9: an accident) on the closed-form accident set Theta = 0?
GS jets as in gsmu.py; b_t = b_tt = 0 imposed as in M6's tangent.py (ISO2): f_2 then g_2 (affine solves). mod p.
usage: isotheta.py seed"""
import sys
sys.path.insert(0, 'swarm/M8'); sys.path.insert(0, 'swarm/L3'); sys.path.insert(0, 'swarm/P1'); sys.path.insert(0, 'swarm/M11')
import numpy as np
from gs_seed import gs_seed
from serp import P, inv_mod
from gsmu import th, par as par0
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 13
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]


def solve(par, k, slot):
    vals = []
    for v in (0, 1, 2):
        pp = [list(x) if isinstance(x, list) else x for x in par]; pp[slot[0]][slot[1]] = v
        vals.append(int(gs_seed(k + 3, *pp)['b'].a[0, k]) % P)
    a0, a1, a2 = vals
    assert (a2 - 2 * a1 + a0) % P == 0
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[slot[0]][slot[1]] = (-a0) * inv_mod((a1 - a0) % P) % P
    return pp


p1 = solve(par, 1, (2, 1))
p2 = solve(p1, 2, (3, 2))
for lab, pp in (('random', par), ('b_t = 0', p1), ('b_t = b_tt = 0', p2)):
    bg = gs_seed(5, *pp)
    print('%-15s b_t=%d b_tt=%d  Theta~=%d' % (lab, int(bg['b'].a[0, 1]) % P, int(bg['b'].a[0, 2]) % P, th(pp)[0]))
