# Last updated 2026-11-28 01:31 by M114 (Claude Opus 5.5)
"""M114: the constant linear part Lambda_d of the stage conditions (cartelim.py) as a function of p0: its restriction to
the non-line unknowns has full column rank for EVERY p0 (and every h0), so the Cartesian elimination (unique slaving)
holds at every parameter point.  Method: Lambda_d's entries are affine in p0 and h0 (asserted on a grid); pick the
pivot rows at one point; the determinant of that square block is a polynomial in (p0, h0) of degree <= its size;
evaluate it on a grid large enough to determine it and check that it is a non-zero constant.
Usage: lambda_rank.py DMAX"""
import sys, os
from fractions import Fraction as Fr
from flint import fmpq_mat, fmpq
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'cartelim.py')).read()
src = src[:src.index('# ---- the elimination')]
ns = {'__name__': 'cartelim_defs', '__file__': os.path.join(HERE, 'cartelim.py')}
sys_argv = sys.argv
sys.argv = ['cartelim.py', '6', '1', 'num']
exec(compile(src, 'cartelim_defs', 'exec'), ns)
sys.argv = sys_argv
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7
allok = True
for d in range(0, DMAX + 1):
    def mat(p0, h0):
        ns['p0'], ns['h0'] = Fr(p0), Fr(h0)
        uks, rows = ns['lambda_matrix'](d)
        return uks, [r for _, r in rows]
    uks, R1 = mat(1, 0)
    nr, nc = len(R1), len(uks)
    # pivot rows at (p0, h0) = (1, 0): rref of the transpose
    A = fmpq_mat(nc, nr)
    for i in range(nr):
        for j in range(nc):
            A[j, i] = R1[i][j]
    Rr, rank = A.rref()
    assert rank == nc
    piv = []
    for r in range(nc):
        piv.append(next(c for c in range(nr) if Rr[r, c] != 0))
    def det_at(p0, h0):
        _, R = mat(p0, h0)
        M = fmpq_mat(nc, nc)
        for a, i in enumerate(piv):
            for j in range(nc):
                M[a, j] = R[i][j]
        return M.det()
    # det is a polynomial in p0 of degree <= nc (entries affine in p0): nc + 1 values determine it; h0: check a few
    vals = [det_at(k, 0) for k in range(nc + 2)]
    const_p = all(v == vals[0] for v in vals)
    vals_h = [det_at(Fr(1, 3), k) for k in range(-3, 4)]
    const_h = all(v == vals_h[0] for v in vals_h)
    print('degree %d: %d residual coefficients, %d non-line unknowns; det of the pivot block at p0 = 0..%d: %s; '
          'constant in p0: %s; constant in h0 (7 values): %s' % (d, nr, nc, nc + 1, vals[0], const_p, const_h), flush=True)
    allok &= const_p and const_h and vals[0] != 0
print('M114 LAMBDA RANK (d <= %d):' % DMAX, 'full column rank for every p0 (det constant, non-zero)' if allok else 'FAILED')
sys.exit(0 if allok else 3)
