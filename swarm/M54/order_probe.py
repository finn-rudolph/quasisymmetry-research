# Last updated 2026-11-19 10:24 by M54 (copy of swarm/M53/order_probe.py; work directory swarm/M54/work/oprobe, series files deleted)
"""Cheap choice of a second column order: for each order, the denominator D(t) mod one prime (series route) and its
gcd with a reference D mod p.  usage: order_probe.py SYS SUPP REF_CERT N order1 order2 ..."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cert_line as cl
from flint import nmod_poly
sysf, supp, ref, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
P = cl.PRIMES[1]
C, Dq, _ = cl.load_cert(ref)
Dref = nmod_poly([cl.mod_coef(c, P) for c in Dq], P)
tmp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work', 'oprobe')
os.makedirs(tmp, exist_ok=True)
for o in sys.argv[5:]:
    st = sysf.replace('.json', '.%s.struct.json' % o)
    if not os.path.exists(st):
        cl.struct(sysf, supp, st, o)
    pre = '%s/%s' % (tmp, o)
    fn = '%s_%d.npz' % (pre, P)
    if os.path.exists(fn):
        os.remove(fn)
    cl.series(sysf, st, pre, 1, 2, N)
    try:
        Pp, Dc, Cm, degs = cl.per_prime(fn, 12)
    except AssertionError as e:
        print('%-12s reconstruction failed (N too small?): %s' % (o, e)); continue
    os.remove(fn)
    D = nmod_poly(Dc, P)
    g = D.gcd(Dref)
    t2 = nmod_poly([1, 0, 1], P)
    print('%-12s deg D = %4d, deg num <= %4d, nonzero unknowns %4d, (t^2+1) | D: %s, gcd with ref: degree %d, factors %s' % (
        o, D.degree(), Cm.shape[0] - 1, int(Cm.any(axis=0).sum()), (D % t2).is_zero(), g.degree(),
        sorted([(f.degree(), e) for f, e in g.factor()[1]])), flush=True)
