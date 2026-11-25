"""M92 prior-art check: the even Jacobian of M56's raw Q-model at s = 0, in two choices of free coordinates.

M56's Q-model (and M70's cores, M65's system 'ET', M79's referee's Model56) fix the free set
{e7_4, e8_0, e8_2, e8_5, e8_6} (free on h g s != 0, fact 176699ef). M40's slice reduction at s = 0 leaves the free
set {e7_0, e8_0, e8_2, e8_5, e8_6} instead. At random complex points y of the 28 remaining coordinates and random
complex (h, g), this prints the smallest singular values of the 28 x 28 Jacobian of the 28 even invariant conditions
with respect to the non-free coordinates (rows scaled by their sum of |terms|, columns by max(|y_i|, 1)), for
s = 0 and s = 1e-3, in both choices. Expected (and found, see the .txt): M56's choice is singular at every point of
s = 0 (smallest singular value at round-off), regular at s != 0; the s = 0 choice is regular at s = 0.
usage: s0_evenjac.py [npoints] [seed]
"""
import sys, os, pickle
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
from ref_et56 import Family, cbin

Q = pickle.load(open(os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl'), 'rb'))
names = Q['names']; nv = len(names)
ih, ig, is_ = names.index('ph'), names.index('pg'), names.index('ps')
npts = int(sys.argv[1]) if len(sys.argv) > 1 else 4
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 92)
for label, FREE in (('M56 free set {e7_4, e8_0, e8_2, e8_5, e8_6}', ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')),
                    ('s = 0 free set {e7_0, e8_0, e8_2, e8_5, e8_6}', ('e7_0', 'e8_0', 'e8_2', 'e8_5', 'e8_6'))):
    fidx = [names.index(n) for n in FREE]
    U = [i for i in range(33) if i not in fidx]
    zero = [names.index(n) for n in ('e8_0', 'e8_2', 'e8_5', 'e8_6')]   # set to 0 (terms dropped)
    F = Family([(r, Q['inv'][lab]) for r, lab in enumerate(Q['inv_labels'])], nv, zero)
    maxe = int(F.ex.max()) + 1
    print(label)
    for k in range(npts):
        x = np.zeros(nv, dtype=complex)
        x[:33] = (rng.normal(size=33) + 1j * rng.normal(size=33)) * 0.5
        x[zero] = 0
        x[ih] = complex(rng.normal(), rng.normal()); x[ig] = complex(rng.normal(), rng.normal())
        out = []
        for s in (0.0, 1e-3):
            x[is_] = s
            P = np.ones((nv + 1, maxe), dtype=complex)
            for e in range(1, maxe):
                P[:nv, e] = P[:nv, e - 1] * x
            mon, dmon = F.ev(P, grad=True)
            dF = cbin((F.tg[:, None] * (nv + 1) + F.var).ravel(), dmon.ravel(), 28 * (nv + 1)).reshape(28, nv + 1)
            sc = np.maximum(np.bincount(F.tg, weights=np.abs(mon), minlength=28), 1e-300)
            A = dF[:, U] * np.maximum(np.abs(x[U]), 1)[None, :] / sc[:, None]
            sv = np.linalg.svd(A, compute_uv=False)
            out.append('s=%g: sv[-2:] = %.1e %.1e (sv[0] %.1e)' % (s, sv[-2], sv[-1], sv[0]))
        print('  point %d: %s' % (k, ';  '.join(out)), flush=True)
