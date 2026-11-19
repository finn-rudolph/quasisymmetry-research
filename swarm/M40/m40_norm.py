"""M40: the norm N(t) = product over the invariant stage-9 jets y over the parameter point t of D(y), where
D = det of the linearised odd system M on 28 fixed columns (26 odd kernel coordinates that carry the rank of C at a
random point, dP, du11).  N(t) = 0 iff some jet over t is not transversally rigid (or the 26 columns degenerate
there): the zeros of N on a line are E_det (theorem.md Sec. 5).  N is a rational function of the line parameter, so
it can be INTERPOLATED from slices: this is the determinant-free way to get E_det on a line as a polynomial.
usage: m40_norm.py p NAME spec     (spec as in m40_census.py; s = 0: chart A (q != 0) only)
Appends 'h g s npoints N' to runs/norm_<NAME>_p<p>.txt.
"""
import sys, os, itertools, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_engine import Model, modp, rref
import m40_red, m40_point as mp
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')


def fixed_columns(M, seed=5):
    """26 odd kernel columns independent at a random point of the coordinate space (mod p), plus dP, du11"""
    p = M.p
    B = M.build(3, 5, 7, verbose=False)
    rng = np.random.default_rng(seed)
    point = {n: int(v) for n, v in zip(B['names'], rng.integers(1, p, len(B['names'])))}
    mat = np.zeros((len(B['odd']), len(M.onames_all)), dtype=np.int64)
    for i, (st, mon, row) in enumerate(B['odd']):
        for n, f in row.items():
            v = f.subs(point); mat[i, M.onames_all.index(n)] = 0 if v.is_zero() else int(v.leading_coefficient())
    piv = rref(mat[:, :len(M.onames)], p)[1]
    assert len(piv) == 26
    return list(piv) + [len(M.onames), len(M.onames) + 1]


def det_K(mat, K):
    A = [list(r) for r in mat]
    n = len(A)
    d = K(1)
    for c in range(n):
        k = next((i for i in range(c, n) if not A[i][c].is_zero()), None)
        if k is None:
            return K(0)
        if k != c:
            A[c], A[k] = A[k], A[c]; d = -d
        d = d * A[c][c]
        iv = A[c][c].inverse()
        for i in range(c + 1, n):
            if not A[i][c].is_zero():
                f = A[i][c] * iv
                A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return d


def norm_at(M, cols, h, g, s, tag='norm'):
    p = M.p
    B = M.build(h, g, s, verbose=False, extra_vars=['zz'])
    Rd = m40_red.reduce_even(B, verbose=False)
    polys = list(Rd['inv']); vs = list(Rd['ev'])
    if modp(s, p) == 0:
        q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
        polys.append(B['gens']['zz'] * q - 1); vs.append('zz')
    st, orbits = mp.solve_points(polys, vs, p, os.path.join(RUNS, '%s_%d.ms' % (tag, os.getpid())), threads=1)
    if st not in ('ok', 'empty'):
        return None, st
    N = 1
    for ob in orbits:
        if ob.coords is None:
            return None, 'multiple root'
        K = ob.K
        vals = mp.full_point(B, Rd, ob.coords, K)
        labels, cols_, mat = mp.odd_matrix_at(B, M, vals, K)
        d = det_K([[r[j] for j in cols] for r in mat], K)
        nv = d.norm() if ob.deg > 1 else d
        N = N * int(str(nv)) % p
    return N, sum(o.deg for o in orbits)


if __name__ == '__main__':
    p = int(sys.argv[1]); name = sys.argv[2]; spec = sys.argv[3]
    rng = {}
    for part in spec.split(';'):
        k, v = part.split('=')
        if v == '*':
            rng[k] = list(range(p))
        elif '..' in v:
            a, b = v.split('..'); rng[k] = list(range(int(a), int(b) + 1))
        else:
            rng[k] = [v]
    M = Model(p, 9, verbose=False)
    cols = fixed_columns(M)
    print('columns:', [M.onames_all[j] for j in cols], flush=True)
    path = os.path.join(RUNS, 'norm_%s_p%d.txt' % (name, p))
    t0 = time.time()
    with open(path, 'a') as fh:
        for h, g, s in itertools.product(rng['h'], rng['g'], rng['s']):
            N, npts = norm_at(M, cols, h, g, s, tag='norm_' + name)
            fh.write('%s %s %s %s %s\n' % (h, g, s, npts, N)); fh.flush()
            if N == 0 or N is None:
                print('(%s,%s,%s): %s points, N = %s' % (h, g, s, npts, N), flush=True)
    print('done in %.0fs: %s' % (time.time() - t0, os.path.relpath(path)), flush=True)
