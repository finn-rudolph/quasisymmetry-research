"""G1 evidence: scan one-parameter families of symmetric jets over all of F_p (p small, e.g. 101) and classify every
rank drop of M_6: accident (extra kernel only in degrees >= 5), grad P = 0, or OTHER (would be a point of G).
Families: axisymmetric (gs_seed) along a random parameter slot; helical with random pitch along a parameter.
usage: P1_PRIME=101 g1scan.py nfam [seed]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from mlib import *
from dhel import dhel_seed
nf = int(sys.argv[1]); sd = int(sys.argv[2]) if len(sys.argv) > 2 else 41
rng = np.random.default_rng(sd); r = lambda: int(rng.integers(1, P))
N, n = 6, 10
slots = [(0, None), (1, None), (6, None), (2, 0), (2, 1), (3, 0), (3, 1), (4, 0), (5, 0)]
other = 0
for f in range(nf):
    par = [r(), r(), [r() for _ in range(6)], [r() for _ in range(6)], [r() for _ in range(5)], [r() for _ in range(5)], r()]
    sl, ix = slots[int(rng.integers(len(slots)))]
    hel = (f % 2 == 1) and not os.environ.get("AXI_ONLY")
    c0 = r()
    counts = {'generic': 0, 'accident': 0, 'gradP0': 0, 'degenerate': 0, 'OTHER': 0}
    for t in range(P):
        pp = [list(x) if isinstance(x, list) else x for x in par]
        if ix is None:
            pp[sl] = t
        else:
            pp[sl][ix] = t
        try:
            if hel:
                d, ok = dhel_seed(n, *pp, -2, (c0, 0))
                if not ok:
                    counts['degenerate'] += 1; continue
                bg = full_bg({k: d[k].val() for k in d}, n)
            else:
                bg = gs_seed(n, *pp)
        except (ZeroDivisionError, AssertionError):
            counts['degenerate'] += 1; continue
        if int(bg['b'].a[0, 0]) % P == 0 or int(bg['C'].a[0, 0]) % P == 0 or int(bg['E'].a[0, 0]) % P == 0:
            counts['degenerate'] += 1; continue
        M, cols = M_of(bg, N)
        K = nullspace(M)
        if len(K) == 5:
            counts['generic'] += 1; continue
        dg = coldeg(cols)
        low = rank(np.array([v[dg <= 4] for v in K]))
        gp = (int(bg['b'].a[0, 1]) % P == 0) and ((2 * int(bg['P'].a[0, 0]) + int(bg['b'].a[1, 0])) % P == 0)
        if gp:
            counts['gradP0'] += 1
        elif low == 0 and len(K) == 6:
            counts['accident'] += 1
        else:
            counts['OTHER'] += 1; other += 1
            print(f'   OTHER at t={t}: kernel {len(K)}, low-degree projection {low}', flush=True)
    print(f'family {f} ({"helical c=%d" % c0 if hel else "axisymmetric"}, slot {sl},{ix}): {counts}', flush=True)
print(f'p = {P}: points of G found: {other}')
