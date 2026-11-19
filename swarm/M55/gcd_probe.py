# Last updated 2026-11-19 11:15 by M55 (Claude Opus 5.5)
"""Pairwise gcds mod p of the denominators D of several series files at the SAME prime (order probe): which pairs of
column orders have gcd(D_1, D_2) = t^k mod p.  usage: gcd_probe.py SER1.npz SER2.npz ..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cert_line as cl
from flint import nmod_poly
Ds = {}
for fn in sys.argv[1:]:
    P, Dc, Cm, degs = cl.per_prime(fn, 12)
    name = os.path.basename(fn).rsplit('_', 1)[0]
    Ds[name] = (P, nmod_poly(Dc, P), int(Cm.any(axis=0).sum()), int((Cm != 0).sum()))
    print('%-16s P %d deg D %4d, non-zero unknowns %4d, non-zero coefficients %8d' % (
        name, P, Ds[name][1].degree(), Ds[name][2], Ds[name][3]), flush=True)
names = sorted(Ds)
for a in range(len(names)):
    for b in range(a + 1, len(names)):
        (P1, D1, _, _), (P2, D2, _, _) = Ds[names[a]], Ds[names[b]]
        assert P1 == P2
        g = D1.gcd(D2)
        fac = [(str(f) if f.degree() <= 2 else 'deg %d' % f.degree(), e) for f, e in g.factor()[1]]
        only_t = all(f.degree() == 1 and int(f.coeffs()[0]) == 0 for f, e in g.factor()[1])
        print('gcd(%s, %s) mod %d: degree %d %s %s' % (names[a], names[b], P1, g.degree(),
                                                      'POWER OF t' if only_t else 'OTHER FACTORS', fac[:8]))
