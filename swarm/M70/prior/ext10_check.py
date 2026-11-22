"""M70: at a slice (h, g, s), s != 0: (1) M40's own slice test (m40_slice.slice_test: rank C, rank M, dim Pi, v in Pi at
every orbit); (2) M40's pointwise stage-10 test (the logic of swarm/M40/t8_ext10.py; temporary files in $M70_TMP).
usage: ext10_check.py p h g s [h g s ...]"""
import sys, os, time
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, ROOT)
from m40_engine import Model, modp
import m40_red, m40_point as mp, m40_ext10, m40_slice
TMP = os.environ.get('M70_TMP', '/tmp')
m40_slice.RUNS = TMP
p = int(sys.argv[1])
M9 = Model(p, 9, verbose=False); M10 = Model(p, 10, verbose=False)
args = sys.argv[2:]
for k in range(0, len(args), 3):
    h, g, s = [Fraction(a) for a in args[k:k + 3]]
    assert modp(s, p) != 0
    t0 = time.time()
    rec = m40_slice.slice_test(M9, h, g, s, threads=1)
    print('M40 slice test:', m40_slice.brief(rec), flush=True)
    B = M9.build(h, g, s, verbose=False)
    B10 = M10.build(h, g, s, verbose=False)
    assert M10.validate(B10, verbose=False)
    assert sorted(str(f) for st, mon, f in B['inv']) == sorted(str(f) for st, mon, f in B10['inv'] if st <= 9)
    Rd = m40_red.reduce_even(B, verbose=False)
    st, orbits = mp.solve_points(list(Rd['inv']), Rd['ev'], p, os.path.join(TMP, 'x10_%d.ms' % os.getpid()), threads=1)
    res = []
    for ob in orbits:
        K = ob.K
        fn = lambda free, ob=ob, K=K: mp.full_point(B, Rd, ob.coords, K, free_vals=free)
        r = m40_ext10.ext10_at_point(M10, B10, fn, Rd['free'], K)
        res.append((ob.deg, r['rankA'], r['rankAb'], r['consistent'], r['affine_ok']))
    ext = sum(d for d, a, ab, c, ok in res if c)
    print('(%s,%s,%s) p=%d: stage 9 %s, %d points; stage 10 (orbit degree, rank A, rank [A|b], extends, affine check): %s; POINTS THAT EXTEND: %d (%.1fs)'
          % (h, g, s, p, st, sum(o.deg for o in orbits), res, ext, time.time() - t0), flush=True)
