"""M56 t3: exact evaluation speed: fmpq_mpoly at dyadic points vs homogenised fmpz_mpoly at integer points."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from m56_track import *
from flint import fmpz_mpoly_ctx
QM = QModel()
seg = Segment(QM, [1, 6, 1], [0, 0, Fraction(-2, 5)])
pts, hgs = start_points(QM, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40', 'runs', 'invQ_1_6_1.json'))
x, its, err = seg.newton_t(pts[5], fmpq(0))
K = 420
xr = [a2q(arb(xi)) for xi in x]       # round to PREC bits
v = QM.vals(xr, seg.prm(fmpq(0)))
t0 = time.time(); Fv = QM.evalF(v); t1 = time.time()
print('fmpq evalF %.3fs' % (t1 - t0), flush=True)
nv = len(QM.names)
zctx = fmpz_mpoly_ctx.get(tuple(QM.names) + ('zz',), Ordering.degrevlex)
H = []
for f in QM.F:
    d = f.total_degree()
    den = fmpz(1)
    for c in f.coeffs():
        den = den * c.q // den.gcd(c.q)
    g = {}
    for mon, c in zip(f.monoms(), f.coeffs()):
        g[tuple(mon) + (d - sum(mon),)] = int(c * den)
    H.append((zctx.from_dict(g), den, d))
two = fmpz(2) ** K
V = [fmpz(int(a * two)) for a in v] + [two]
assert all(fmpq(int(a * two)) == a * two for a in v)
t0 = time.time()
out = [g(*V) for g, den, d in H]
t1 = time.time()
print('fmpz homogenised evalF %.3fs' % (t1 - t0), flush=True)
ok = all(fmpq(o) / (den * two ** d) == fv for o, (g, den, d), fv in zip(out, H, Fv))
print('agree exactly:', ok)
