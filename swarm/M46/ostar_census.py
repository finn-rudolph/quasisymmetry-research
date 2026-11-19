"""M46: evidence for condition (O): the Hilbert function of O/I(p) at O*(p) (19 rows, mod 2^31 - 1, reduce3) at
random rational parameter points; (O) predicts 1,3,5,7,7,6,6,3,3,3 (L = 17) at every generic point.
usage: ostar_census.py n [seed]   -> appends to runs/ostar_census.txt"""
import sys, random, os, time
from fractions import Fraction
from reduce3 import reduced, auto_pivots, P_DEF
from dualmult import dual_dims
from m46lib import RUNS

n = int(sys.argv[1])
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 46)
fn = os.path.join(RUNS, 'ostar_census.txt')
T = 9
exp = [1, 3, 5, 7, 7, 6, 6, 3, 3, 3]
for i in range(n):
    p = tuple(Fraction(random.choice([-1, 1]) * random.randint(1, 12), random.randint(1, 7)) for _ in range(3))
    z = [-32 / p[1], Fraction(0), Fraction(0), 32 / p[1]]
    t0 = time.time()
    try:
        pr, pv = auto_pivots('nr2', z, p, list(range(19)))
        psi, names, subs = reduced('nr2', z, p, list(range(19)), pr, pv, T, P_DEF)
        u = dual_dims(psi, len(names), T, P_DEF, verbose=False)
        h = [u[0]] + [u[k] - u[k - 1] for k in range(1, len(u))]
        line = 'p = %s: rank A %d, h = %s, L = %d, as predicted: %s  (%.0fs)' % (
            ','.join(str(v) for v in p), len(pr), h, sum(h) - (3 * T), h == exp, time.time() - t0)
    except Exception as e:
        line = 'p = %s: FAILED %r' % (','.join(str(v) for v in p), e)
    open(fn, 'a').write(line + '\n')
    print(line, flush=True)
