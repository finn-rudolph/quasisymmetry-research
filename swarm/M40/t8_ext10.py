"""M40 t8: pointwise stage-10 extension test at ALL invariant stage-9 jets of a slice (h, g, s): the direct decision
of (AX) at the slice in this lane's engine, to compare with the reduced statement (R).  usage: t8_ext10.py p h g s [...]"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model, modp
import m40_red, m40_point as mp, m40_ext10
p = int(sys.argv[1])
M9 = Model(p, 9, verbose=False)
M10 = Model(p, 10, verbose=False)
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
args = sys.argv[2:]
for k in range(0, len(args), 3):
    h, g, s = [Fraction(a) for a in args[k:k + 3]]
    t0 = time.time()
    B = M9.build(h, g, s, verbose=False, extra_vars=['zz'])
    B10 = M10.build(h, g, s, verbose=False)
    assert M10.validate(B10, verbose=False)
    # the stage <= 9 equations of the two models coincide (same kernel bases)
    s9 = sorted(str(f) for st, mon, f in B['inv'])
    s10 = sorted(str(f) for st, mon, f in B10['inv'] if st <= 9)
    assert s9 == s10, 'stage-9 parts of the two models differ'
    Rd = m40_red.reduce_even(B, verbose=False)
    gens = B['gens']
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    uy = 2 * m40_red.compose(B['extras']['u1_200'], Rd['esub'])
    if modp(s, p) != 0:
        charts = [('i', list(Rd['inv']), Rd['ev'])]
    else:
        charts = [('A', list(Rd['inv']) + [gens['zz'] * q - 1], Rd['ev'] + ['zz']),
                  ('B', list(Rd['inv']) + [q, gens['zz'] * uy - 1], Rd['ev'] + ['zz'])]
    for name, polys, vs in charts:
        st, orbits = mp.solve_points(polys, vs, p, os.path.join(RUNS, 't8_%d.ms' % os.getpid()))
        res = []
        for ob in orbits:
            K = ob.K
            fn = lambda free, ob=ob, K=K: mp.full_point(B, Rd, ob.coords, K, free_vals=free)
            r = m40_ext10.ext10_at_point(M10, B10, fn, Rd['free'], K)
            res.append((ob.deg, r['rankA'], r['rankAb'], r['consistent'], r['affine_ok']))
        ext = sum(d for d, a, ab, c, ok in res if c)
        print('(%s,%s,%s) p=%d chart %s: %s, %d points; stage-10 linear system %d eqs in %d unknowns; (orbit degree, rank A, rank [A|b], extends, affine check): %s; POINTS THAT EXTEND: %d (%.1fs)'
              % (h, g, s, p, name, st, sum(o.deg for o in orbits), 12, len(Rd['free']) + 7, res, ext, time.time() - t0), flush=True)
