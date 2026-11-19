"""bit sizes of the exact canonical solution A(h, s)^(-1) e over Q at rational points (struct of an order)"""
import sys, time
sys.argv = [sys.argv[0]] + sys.argv[1:]
import importlib.util
spec = importlib.util.spec_from_file_location('biv59', sys.argv[1]); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
B.PLANE = sys.argv[3]
from flint import fmpq_mat, fmpq
from fractions import Fraction
B.setup(sys.argv[2])
n = B.n
for pt in sys.argv[4:]:
    t0 = time.time()
    h, s = (Fraction(x) for x in pt.split(','))
    A = [[0] * n for _ in range(n)]
    for (r, c, bp) in B.ent:
        v = sum(q * h ** a * s ** b for (a, b), q in bp.items())
        A[r][c] += v
    M = fmpq_mat(n, n, [fmpq(x.numerator, x.denominator) for row in A for x in row])
    e = fmpq_mat(n, 1, [fmpq(1 if i == B.one else 0) for i in range(n)])
    try:
        u = M.solve(e)
    except ZeroDivisionError:
        print("point", pt, "singular"); continue
    bits = [max(int(abs(x.p)).bit_length(), int(x.q).bit_length()) for x in u.entries() if x != 0]
    dens = set(int(x.q).bit_length() for x in u.entries() if x != 0)
    print('point', pt, 'nonzero', len(bits), 'max bits', max(bits), 'max denominator bits', max(dens), '%.1f s' % (time.time() - t0), flush=True)
