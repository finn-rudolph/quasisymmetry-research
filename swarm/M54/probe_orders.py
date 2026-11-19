# Last updated 2026-11-19 10:26 by M54
"""Choice of column orders without a reference certificate: for each order, D(t) mod one 31-bit prime (series route of
cert_line.py), its factorisation pattern mod p and the power of t in it; then the pairwise gcds mod p with the power of t
removed (a non-zero degree = a shared non-guard factor mod p, to be avoided).  Series files are deleted.
usage: probe_orders.py SYS SUPP N order1 order2 ...      (structs SYS.<order>.struct.json are made when missing)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cert_line as cl
from flint import nmod_poly
sysf, supp, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
P = cl.PRIMES[1]
tmp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work', 'oprobe')
os.makedirs(tmp, exist_ok=True)
Ds = {}
for o in sys.argv[4:]:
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
        print('%-12s reconstruction failed (N too small?): %s' % (o, e), flush=True)
        os.remove(fn)
        continue
    os.remove(fn)
    D = nmod_poly(Dc, P)
    tp = 0
    while D.coeffs()[tp] == 0:
        tp += 1
    Ds[o] = nmod_poly(D.coeffs()[tp:], P)
    fac = sorted([(f.degree(), e) for f, e in Ds[o].factor()[1]], key=lambda x: (-x[0], x[1]))
    print('%-12s deg D = %4d = t^%d * (degree %d; factors (deg, mult) %s), deg num <= %4d, nonzero unknowns %4d' % (
        o, D.degree(), tp, Ds[o].degree(), fac[:12], Cm.shape[0] - 1, int(Cm.any(axis=0).sum())), flush=True)
os_ = list(Ds)
print('pairwise gcd degrees mod %d (power of t removed):' % P)
for i, a in enumerate(os_):
    print('   %-12s %s' % (a, ' '.join('%s:%d' % (b, Ds[a].gcd(Ds[b]).degree()) for b in os_[i + 1:])), flush=True)
