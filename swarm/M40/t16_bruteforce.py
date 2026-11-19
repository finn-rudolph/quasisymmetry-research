"""M40 t16: third opinion on Pi(y) at F_p-rational invariant stage-9 jets: no kernel coordinates, no conditions, no
polynomial linearisation.  The full bilinear system of M16 (swarm/M16/vj.py): J = Jacobian at the numeric jet,
    J_oo = rows: all sigma-odd equations of levels <= 9; columns: all sigma-odd unknowns of levels 3..9,
    dim Pi = 2 - ( rank [J_oo | J dP | J du11] - rank J_oo ).
usage: t16_bruteforce.py p h g s"""
import sys, os
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_engine import Model, modp, rref
import m40_red, m40_point as mp
p = int(sys.argv[1]); h, g, s = [Fraction(a) for a in sys.argv[2:5]]
M = Model(p, 9, verbose=False)
B = M.build(h, g, s, verbose=False, extra_vars=['zz'])
Rd = m40_red.reduce_even(B, verbose=False)
names = B['names']
polys = list(Rd['inv']); vs = list(Rd['ev'])
if modp(s, p) == 0:
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    polys.append(B['gens']['zz'] * q - 1); vs.append('zz')
st, orbits = mp.solve_points(polys, vs, p, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', 't16_%d.ms' % os.getpid()))
S = M.S
n1 = 0
for ob in orbits:
    if ob.deg != 1:
        continue
    n1 += 1
    K = ob.K
    vals = mp.full_point(B, Rd, ob.coords, K)
    point = {n: int(str(vals[n])) for n in M.enames}
    # numeric jet of levels <= 8 from the model, then level 9 by an affine solve in M16's system
    X = np.zeros(M.nunk, dtype=np.int64)
    for i in range(M.nunk):
        if M.lev[i] <= 8:
            v = B['X0'][i].subs(point)
            X[i] = 0 if v.is_zero() else int(v.leading_coefficient())
    res = S.residual(X) % p
    ok8 = not np.any(res[M.rlev <= 8])
    J = S.jacobian(X)
    c9 = np.nonzero(M.lev == 9)[0]; r9 = np.nonzero(M.rlev == 9)[0]
    from m40_engine import _g21
    x9, N9 = _g21.solve_affine(J[np.ix_(r9, c9)], (-res[r9]) % p, p)
    assert x9 is not None, 'the stage-9 conditions fail at this point'
    X[c9] = x9
    res = S.residual(X) % p
    ok9 = not np.any(res)
    J = S.jacobian(X)
    orow = np.nonzero(M.rowsgn == -1)[0]
    zrow = np.nonzero(M.rowsgn == 0)[0]
    ocol = np.nonzero((M.sgn == -1) & (M.lev >= 3))[0]
    Joo = J[np.ix_(orow, ocol)] % p
    cP = (J[orow] @ M.dP) % p; cu = (J[orow] @ M.d11) % p
    r0 = len(rref(Joo, p)[1])
    r2 = len(rref(np.column_stack([Joo, cP, cu]), p)[1])
    rP = len(rref(np.column_stack([Joo, cP]), p)[1]); ru = len(rref(np.column_stack([Joo, cu]), p)[1])
    iq = [i for i, c in enumerate(S.cols) if c[0] == 'u' and c[1] == 3 and c[2] == 2 and tuple(M.R.mons[c[3]]) == (2, 0, 0)][0]
    qv = 2 * int(X[iq]) % p
    hh, gg, ss = modp(h, p), modp(g, p), modp(s, p)
    vP, vu = (qv + 4 * hh * ss) % p, (-qv + (gg - 4 * hh) * ss) % p
    rv = len(rref(np.column_stack([Joo, (vP * cP + vu * cu) % p]), p)[1])
    print('F_p-rational jet: all equations of levels <= 8: %s, <= 9: %s; odd rows %d (rows of undetermined parity: %d), odd unknowns %d; rank J_oo %d, with dP %d, with du11 %d, with both %d  => dim Pi = %d; q = %d, v = (%d, %d), rank [J_oo | vP J dP + vu J du11] = %d => v in Pi: %s'
          % (ok8, ok9, len(orow), len(zrow), len(ocol), r0, rP, ru, r2, 2 - (r2 - r0), qv, vP, vu, rv, rv == r0))
print('%d F_p-rational jets among %d points' % (n1, sum(o.deg for o in orbits)))
