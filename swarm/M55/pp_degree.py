# Last updated 2026-11-19 11:01 by M55 (Claude Opus 5.5)
"""Per-prime reconstruction of one series file (cert_line.series): deg D, the factors of D mod p (degrees), deg num,
non-zero unknowns, and the number of coefficients a certificate would have.  Optionally the gcd with the D of another
series file (two column orders) mod p.  usage: pp_degree.py SER.npz [SER2.npz] [--margin 12]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cert_line as cl
from flint import nmod_poly
t = time.time()
fs = [a for a in sys.argv[1:] if a.endswith('.npz')]
res = []
for fn in fs:
    P, Dc, Cm, (dn, dd) = cl.per_prime(fn, 12)
    D = nmod_poly(Dc, P)
    nz = Cm.any(axis=0)
    ncoef = int((Cm[:, nz] != 0).sum())
    tpow = 0
    while D.degree() > 0 and int(D.coeffs()[0]) == 0 and tpow < 10000:
        D = nmod_poly(D.coeffs()[1:], P) if False else D
        break
    fac = sorted([(f.degree(), e) for f, e in D.factor()[1]], key=lambda x: -x[0] * x[1])
    low = [(str(f), e) for f, e in D.factor()[1] if f.degree() <= 2]
    print('%s: P = %d, deg D = %d (Pade: deg num %d, deg den %d), numerator degree <= %d, non-zero unknowns %d of %d, '
          'non-zero coefficients %d; factors of D mod P (deg, mult): %s; low-degree factors: %s (%.1f s)' % (
              os.path.basename(fn), P, D.degree(), dn, dd, Cm.shape[0] - 1, int(nz.sum()), Cm.shape[1], ncoef,
              fac[:12], low[:6], time.time() - t), flush=True)
    res.append((P, D))
if len(res) == 2 and res[0][0] == res[1][0]:
    g = res[0][1].gcd(res[1][1])
    print('gcd of the two D mod P: degree %d, factors %s' % (g.degree(), [(str(f) if f.degree() <= 2 else 'deg %d' % f.degree(), e) for f, e in g.factor()[1]]))
