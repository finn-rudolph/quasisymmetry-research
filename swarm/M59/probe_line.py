# Last updated 2026-11-19 17:35 by M59
"""probe_line.py: D(t) mod one prime for several column orders of a line system (struct made if missing); degrees,
multiplicities of given guard polynomials, factor degrees of the rest, pairwise gcds of the rests.
(After the prior-art checker's probe59.py.)  usage: probe_line.py SYS SUPP N 'g1;g2;...' order1 order2 ...
guards as coefficient lists from degree 0 up, e.g. '0,1;1,0,1' = t, t^2 + 1"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'M57'))
import cert_line as cl
from flint import nmod_poly
from fractions import Fraction

sysf, supp, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
P = cl.PRIMES[1]
gl = []
for g in [x for x in sys.argv[4].split(';') if x]:
    gl.append(nmod_poly([Fraction(c).numerator * pow(Fraction(c).denominator, -1, P) % P for c in g.split(',')], P))
tmp = os.path.join(os.path.dirname(os.path.abspath(sysf)), 'oprobe')
os.makedirs(tmp, exist_ok=True)
rests = {}
for o in sys.argv[5:]:
    t0 = time.time()
    st = os.path.join(os.path.dirname(os.path.abspath(supp)), os.path.basename(sysf).replace('.json', '.%s.struct.json' % o))
    if not os.path.exists(st):
        cl.struct(sysf, supp, st, o)
    pre = '%s/%s_%s' % (tmp, os.path.basename(sysf), o)
    fn = '%s_%d.npz' % (pre, P)
    if os.path.exists(fn):
        os.remove(fn)
    cl.series(sysf, st, pre, 1, 2, N)
    try:
        Pp, Dc, Cm, degs = cl.per_prime(fn, 12)
    except AssertionError as e:
        print('%-12s reconstruction failed (N too small?): %s' % (o, e), flush=True)
        os.remove(fn)
        continue
    os.remove(fn)
    D = nmod_poly(Dc, P)
    rest, mult = D, []
    for g in gl:
        k = 0
        while (rest % g).is_zero():
            rest = rest // g
            k += 1
        mult.append(k)
    fac = sorted([(f.degree(), e) for f, e in rest.factor()[1]], reverse=True) if rest.degree() > 0 else []
    rests[o] = rest
    print('%-12s deg D = %4d, guard multiplicities %s, rest factors %s, numerator degree <= %d, non-zero unknowns %d, '
          'numerator coefficients %d, %.0f s' % (o, D.degree(), mult, fac[:10], Cm.shape[0] - 1, int(Cm.any(axis=0).sum()),
                                                int((Cm != 0).sum()), time.time() - t0), flush=True)
ks = list(rests)
for i in range(len(ks)):
    for j in range(i + 1, len(ks)):
        g = rests[ks[i]].gcd(rests[ks[j]])
        print('gcd(%s, %s) of the rests: degree %d %s' % (ks[i], ks[j], g.degree(),
                                                         sorted([(f.degree(), e) for f, e in g.factor()[1]])[:8] if g.degree() > 0 else ''), flush=True)
if len(ks) >= 3:
    g = rests[ks[0]]
    for k in ks[1:]:
        g = g.gcd(rests[k])
    print('gcd of all rests: degree %d' % g.degree())
