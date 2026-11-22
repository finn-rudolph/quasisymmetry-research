"""M70 prior-art check, test (c), third part: the odd core at numeric slices, mod p.

At a slice (h, g, s): M40's odd matrix, Gaussian elimination with constant pivots on the same 22 columns as the
symbolic run (odd_core.py), leaving the 6 x 6 odd core N on the columns (o3_0, o3_2, o3_3, o4_2, Pp, q11).
1. K45: compose N with the slice's even substitution and list the free coordinates (e7_4, e8_0, e8_2, e8_5, e8_6 at a
   generic slice) that occur in it.
2. At every Galois orbit of invariant stage-9 jets of the slice: rank C, dim Pi and "v in Pi" from N against M40's full
   28 x 32 matrix M (m40_slice's definitions).
usage: odd_core_slice.py p h,g,s [h,g,s ...]
"""
import sys, os, time
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from m40_engine import Model, modp
import m40_red, m40_point as mp

PIVCOLS = ['o3_1', 'o4_1', 'o4_3', 'o4_0', 'o5_1', 'o5_2', 'o5_4', 'o5_0', 'o6_1', 'o6_4', 'o6_2', 'o5_3', 'o6_0', 'o7_3',
           'o6_3', 'o7_5', 'o7_1', 'o7_2', 'o7_0', 'o8_3', 'o8_2', 'o8_1']
CORE = ['o3_0', 'o3_2', 'o3_3', 'o4_2', 'Pp', 'q11']
ZEROC = ['o7_4', 'o8_0', 'o8_4', 'o8_5']
p = int(sys.argv[1])
M = Model(p, 9, verbose=False)
cols = M.onames_all
for arg in sys.argv[2:]:
    t0 = time.time()
    h, g, s = [int(x) for x in arg.split(',')]
    B = M.build(Fraction(h), Fraction(g), Fraction(s), verbose=False)
    names = B['names']; ctx = B['ctx']
    ZERO = ctx.from_dict({})
    A = [[d.get(c, ZERO) for c in cols] for (st, mon, d) in B['odd']]
    used = set()
    for c in PIVCOLS:
        j = cols.index(c)
        cand = [i for i in range(len(A)) if i not in used and A[i][j].is_constant() and not A[i][j].is_zero()]
        assert cand, 'no constant pivot for %s' % c
        i = min(cand, key=lambda i: sum(len(x) for x in A[i]))
        used.add(i)
        piv = int(A[i][j].coefficient(0)); pinv = pow(piv, -1, p)
        for k in range(len(A)):
            if k != i and not A[k][j].is_zero():
                a = A[k][j]
                A[k] = [A[k][t] - (a * pinv) * A[i][t] for t in range(len(cols))]
    left = [i for i in range(len(A)) if i not in used]
    assert all(A[i][cols.index(c)].is_zero() for i in left for c in ZEROC), 'a zero column is not zero'
    N = [[A[i][cols.index(c)] for c in CORE] for i in left]
    Rd = m40_red.reduce_even(B, verbose=False)
    Nr = [[m40_red.compose(f, Rd['esub']) for f in r] for r in N]
    fidx = {n: names.index(n) for n in Rd['free']}
    present = sorted(set(n for r in Nr for f in r if not f.is_zero() for n, k in fidx.items() if f.degrees()[k]))
    print('(%d,%d,%d) p=%d: free coordinates %s; in the odd core after substitution: %s' % (h, g, s, p, Rd['free'], present or 'none'), flush=True)
    print('   even core: %d equations in %d unknowns %s, terms %s, degrees %s' % (len(Rd['inv']), len(Rd['ev']), Rd['ev'],
          [len(f) for f in Rd['inv']], [f.total_degree() for f in Rd['inv']]))
    print('   odd core N in them (terms/degree): %s' % ' | '.join(' '.join('%d/%d' % (len(f), f.total_degree()) for f in r) for r in Nr), flush=True)
    st, orbits = mp.solve_points(list(Rd['inv']), Rd['ev'], p, os.path.join(os.environ.get('M70_TMP', '/tmp'), 'ocs_%d.ms' % os.getpid()), threads=1)
    agree = 0; stats = []
    for ob in orbits:
        if ob.coords is None:
            continue
        K = ob.K
        vals = mp.full_point(B, Rd, ob.coords, K)
        _, _, mat = mp.odd_matrix_at(B, M, vals, K)
        iP, iu = cols.index('Pp'), cols.index('q11')
        Cm = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
        rC, rM = mp.rank_K(Cm, K), mp.rank_K(mat, K)
        Nv = [[mp.eval_poly(f, names, vals, K) for f in r] for r in N]
        rC6 = mp.rank_K([r[:4] for r in Nv], K); rN = mp.rank_K(Nv, K)
        q = K(2) * mp.eval_poly(B['extras']['u2_200'], names, vals, K)
        vP = q + K(4) * K(h % p) * K(s % p); vu = -q + (K(g % p) - K(4) * K(h % p)) * K(s % p)
        aug = [r[:4] + [vP * r[4] + vu * r[5]] for r in Nv]
        vinN = mp.rank_K(aug, K) == rC6
        augM = [[x for j, x in enumerate(r) if j not in (iP, iu)] + [vP * r[iP] + vu * r[iu]] for r in mat]
        vinM = mp.rank_K(augM, K) == rC
        ok = (rC == 22 + rC6) and (rM - rC == rN - rC6) and (vinN == vinM)
        agree += ok
        stats.append((ob.deg, rC, rM, rC6, rN, vinN, vinM))
    print('   %d orbits (%d jets): odd core agrees with M at %d orbits; (deg, rank C, rank M, rank C\', rank N, vin N, vin M) where not generic: %s (%.1fs)'
          % (len(orbits), sum(o.deg * o.mult for o in orbits), agree, [x for x in stats if x[2] < 28 or x[1] < 26 or x[5]], time.time() - t0), flush=True)
