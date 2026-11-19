"""D(t) mod one prime for several column orders on a line system; factor degrees; pairwise gcds; guard roots.
usage: probe59.py SYS SUPP N guardroots(comma, as p/q) order1 order2 ..."""
import sys, os, json, time
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
from flint import nmod_poly
from fractions import Fraction
sysf, supp, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
groots = [Fraction(x) for x in sys.argv[4].split(',') if x]
P = cl.PRIMES[1]
tmp = os.path.dirname(os.path.abspath(sysf)) + '/oprobe'
os.makedirs(tmp, exist_ok=True)
Ds = {}
for o in sys.argv[5:]:
    t0 = time.time()
    st = sysf.replace('.json', '.%s.struct.json' % o)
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
        print('%-12s reconstruction failed (N too small?): %s' % (o, e), flush=True); continue
    D = nmod_poly(Dc, P)
    rest = D; gpart = []
    for r in groots:
        lin = nmod_poly([(-r.numerator * pow(r.denominator, -1, P)) % P, 1], P)
        k = 0
        while (rest % lin).is_zero():
            rest = rest // lin; k += 1
        gpart.append(k)
    fac = sorted([(f.degree(), e) for f, e in rest.factor()[1]], reverse=True)
    nz = int(Cm.any(axis=0).sum())
    ncoef = int((Cm != 0).sum())
    Ds[o] = rest
    os.remove(fn)
    print('%-12s deg D = %4d, guard-root multiplicities %s, rest factors %s, deg num <= %4d, nonzero unknowns %4d, numerator coeffs %d, %.0f s' % (
        o, D.degree(), gpart, fac[:12], Cm.shape[0] - 1, nz, ncoef, time.time() - t0), flush=True)
ks = list(Ds)
for i in range(len(ks)):
    for j in range(i + 1, len(ks)):
        g = Ds[ks[i]].gcd(Ds[ks[j]])
        print('gcd(%s, %s) off guards: degree %d %s' % (ks[i], ks[j], g.degree(), sorted([(f.degree(), e) for f, e in g.factor()[1]])[:8]), flush=True)
