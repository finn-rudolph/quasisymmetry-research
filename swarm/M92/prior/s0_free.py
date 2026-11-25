"""M92 prior-art check: at s = 0, does Pi(y) depend on the free even coordinates?

At s = 0 M40's slice reduction (m40_red.reduce_even, unit pivots) leaves the free set {e7_0, e8_0, e8_2, e8_5, e8_6},
not the set {e7_4, e8_0, e8_2, e8_5, e8_6} of s != 0 (M56's Q-model, M70's cores, K45/EC9 = fact 176699ef, which is
stated on h g s != 0 only). For every Galois orbit of chart A (q != 0) on a slice (h, g, 0) mod p, the linearised odd
matrix M = [C | c_P | c_u] is evaluated with the free coordinates 0 and with random values; printed: whether the
matrices are equal, and rank C, rank M, dim Pi, "(1, -1) in Pi" for each choice.
usage: s0_free.py p h g [h g ...]          (M40's engine; msolve through m40_point.solve_points)
"""
import sys, os, random
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from m40_engine import Model, modp
import m40_red, m40_point as mp
from qslib import msolve as _qm
# The workstation's msolve master build has no pass of the master suite yet (M91): this test names msolve 0.11.0
# explicitly (allowed by rules/CLUSTER.md; the answers here are CLAIM-level point solves at one prime).
_qm.default_executable = lambda: _qm.admit('/usr/bin/msolve')

p = int(sys.argv[1]); args = sys.argv[2:]
OUTDIR = os.environ.get('S0_TMP', '/tmp')
M = Model(p, 9)
rnd = random.Random(92)
for k in range(0, len(args), 2):
    h, g = Fraction(args[k]), Fraction(args[k + 1]); s = Fraction(0)
    B = M.build(h, g, s, verbose=False, extra_vars=['zz'])
    Rd = m40_red.reduce_even(B, verbose=False)
    gens = B['gens']
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    polys = list(Rd['inv']) + [gens['zz'] * q - 1]
    st, orbits = mp.solve_points(polys, Rd['ev'] + ['zz'], p, os.path.join(OUTDIR, 'm92_s0free_%d.ms' % os.getpid()),
                                 timeout=600, threads=1)
    print('(%s, %s, 0) mod %d: free %s; chart A %s, %d orbits, %d points' % (h, g, p, Rd['free'], st, len(orbits),
          sum(o.deg * o.mult for o in orbits)), flush=True)
    names = B['names']
    nsame = ndiff = 0
    for ob in orbits:
        if ob.coords is None:
            print('  orbit deg %d: multiple root, skipped' % ob.deg); continue
        K = ob.K
        res = []
        for trial in range(int(os.environ.get('S0_TRIALS', '3'))):
            fv = {} if trial == 0 else {n: rnd.randrange(1, p) for n in Rd['free']}
            vals = mp.full_point(B, Rd, ob.coords, K, free_vals=fv)
            labels, cols, mat = mp.odd_matrix_at(B, M, vals, K)
            iP, iu = cols.index('Pp'), cols.index('q11')
            Cm = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
            rC = mp.rank_K(Cm, K); rM = mp.rank_K(mat, K); dpi = 2 - (rM - rC)
            vin = None
            if dpi > 0:
                ker, _ = mp.kernel_K(mat, K)
                proj = [[v[iP], v[iu]] for v in ker]
                vin = bool(mp.in_span(proj, [K(1), K(-1)], K))
                if dpi == 1:
                    d = [x for x in proj if not (x[0].is_zero() and x[1].is_zero())][0]
                    vin = (vin, str(d[1] / d[0]) if not d[0].is_zero() else 'inf')   # the direction b/a of Pi
            res.append((mat, rC, rM, dpi, vin))
        same = all(all(a == b for ra, rb in zip(res[0][0], r[0]) for a, b in zip(ra, rb)) for r in res[1:])
        nsame += same; ndiff += (not same)
        if (not same) or res[0][3] > 0:
            print('  orbit deg %d: M independent of the free coordinates: %s; (rC, rM, dimPi, (1,-1) in Pi) = %s' % (
                ob.deg, same, [(r[1], r[2], r[3], r[4]) for r in res]), flush=True)
    print('  orbits with M independent of the free coordinates: %d, dependent: %d' % (nsame, ndiff), flush=True)
