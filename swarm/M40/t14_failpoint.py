"""M40 t14: a second look at a slice where (R_A) fails: at every orbit with a rank drop, v in Pi(y) is re-tested in
the form  rank [C | c_P v_P + c_u v_u] = rank C  (no kernel basis).  usage: t14_failpoint.py p h g s"""
import sys, os
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model, modp
import m40_red, m40_point as mp
p = int(sys.argv[1]); h, g, s = [Fraction(a) for a in sys.argv[2:5]]
M = Model(p, 9, verbose=False)
B = M.build(h, g, s, verbose=False, extra_vars=['zz'])
assert M.validate(B, verbose=False)
Rd = m40_red.reduce_even(B, verbose=False)
names = B['names']
polys = list(Rd['inv'])
vs = Rd['ev']
if modp(s, p) == 0:
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    polys = polys + [B['gens']['zz'] * q - 1]; vs = vs + ['zz']
st, orbits = mp.solve_points(polys, vs, p, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', 't14_%d.ms' % os.getpid()))
for ob in orbits:
    K = ob.K
    vals = mp.full_point(B, Rd, ob.coords, K)
    # all 28 unreduced even conditions hold at the point
    ok = all(mp.eval_poly(f, names, vals, K).is_zero() for st_, mon, f in B['inv'])
    labels, cols, mat = mp.odd_matrix_at(B, M, vals, K)
    iP, iu = cols.index('Pp'), cols.index('q11')
    C = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
    rC, rM = mp.rank_K(C, K), mp.rank_K(mat, K)
    if rM - rC == 2:
        continue
    qv = K(2) * mp.eval_poly(B['extras']['u2_200'], names, vals, K)
    hh, gg, ss = K(modp(h, p)), K(modp(g, p)), K(modp(s, p))
    vP, vu = qv + K(4) * hh * ss, -qv + (gg - K(4) * hh) * ss
    aug = [c + [r[iP] * vP + r[iu] * vu] for c, r in zip(C, mat)]
    rA = mp.rank_K(aug, K)
    augP = [c + [r[iP]] for c, r in zip(C, mat)]; augU = [c + [r[iu]] for c, r in zip(C, mat)]
    print('orbit of degree %d: even conditions hold: %s; rank C %d, rank M %d; rank [C | c_P] %d, rank [C | c_u] %d; rank [C | c_P vP + c_u vu] %d  => v in Pi: %s;  v = (%s, %s), q = %s, vP + vu = g s = %s'
          % (ob.deg, ok, rC, rM, mp.rank_K(augP, K), mp.rank_K(augU, K), rA, rA == rC, vP, vu, qv, vP + vu))
