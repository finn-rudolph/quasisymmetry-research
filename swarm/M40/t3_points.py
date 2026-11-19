"""M40 t3: pointwise test of the linearised odd system at the invariant stage-9 jets of a slice.
usage: t3_points.py p h g s [h g s ...]"""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from m40_engine import Model, modp
import m40_red, m40_point as mp
p = int(sys.argv[1])
M = Model(p, 9)
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
args = sys.argv[2:]
for k in range(0, len(args), 3):
    h, g, s = [Fraction(a) for a in args[k:k + 3]]
    t0 = time.time()
    B = M.build(h, g, s, verbose=False)
    assert M.validate(B, verbose=False)
    Rd = m40_red.reduce_even(B)
    ctx = B['ctx']; names = B['names']
    polys = list(Rd['inv'])
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    uy = 2 * m40_red.compose(B['extras']['u1_200'], Rd['esub'])
    print('q =', str(q)[:80], '| uy2 =', str(uy)[:80])
    tag = 't3_%s_%s_%s_p%d' % (h, g, s, p)
    tag = tag.replace('/', 'o').replace('-', 'm')
    st, orbits = mp.solve_points(polys, Rd['ev'], p, os.path.join(RUNS, tag + '.ms'))
    print((h, g, s), 'solve:', st, 'orbits (deg x mult):', [(o.deg, o.mult) for o in orbits], '%.1fs' % (time.time() - t0), flush=True)
    for ob in orbits:
        if ob.coords is None:
            continue
        K = ob.K
        vals = mp.full_point(B, Rd, ob.coords, K)
        labels, cols, mat = mp.odd_matrix_at(B, M, vals, K)
        zero_cols = [c for j, c in enumerate(cols) if all(r[j].is_zero() for r in mat)]
        rk = mp.rank_K(mat, K)
        print('   orbit deg %d: odd matrix %d x %d, rank %d, zero columns %s (%.1fs)' % (ob.deg, len(mat), len(cols), rk, zero_cols, time.time() - t0), flush=True)
        # dependence on the free even coordinates?
        vals2 = mp.full_point(B, Rd, ob.coords, K, free_vals={n: 17 + 5 * i for i, n in enumerate(Rd['free'])})
        _, _, mat2 = mp.odd_matrix_at(B, M, vals2, K)
        print('   with other free even coordinates: rank %d' % mp.rank_K(mat2, K), flush=True)
        ker, piv = mp.kernel_K(mat, K)
        iP, iu = cols.index('Pp'), cols.index('q11')
        proj = [[v[iP], v[iu]] for v in ker]
        print('   kernel dim %d; rank of its projection to (dP, du11): %d' % (len(ker), mp.rank_K(proj, K) if proj else 0), flush=True)
