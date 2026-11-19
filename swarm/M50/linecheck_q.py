"""M50: first-principles check of the coordinate map over Q (exact) at p0 and one random point, stage 10:
on l, u = grad F x grad G / W gives u.B = 1, u_y B_z - u_z B_y = a(X), F'/(2F) = k(X), W/(2 k b^6) = g(X) (to X^7)."""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e50 import Exporter
for pt in ((1, -2, Fraction(3, 2)), (Fraction(7, 3), Fraction(11, 5), Fraction(-13, 6))):
    t0 = time.time()
    E = Exporter(10, point=[Fraction(x) for x in pt], p=0, verbose=False)
    raw = E.raw()
    print('point', pt, 'over Q:', E.linecheck(7), '%.1fs' % (time.time() - t0), flush=True)
