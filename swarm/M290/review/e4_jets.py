"""Referee: E4 with the lane's ball-arithmetic jets (second engine): T(Re M_0 + t Re[c N_1]) at |c| = t."""
import sys, io, contextlib
sys.path.insert(0, 'swarm/M290/code')
with contextlib.redirect_stdout(io.StringIO()):
    from b_bz import bz_mode, null_mode, real_of, lam, pts   # b_bz prints its own tests on import
from b_modes import *

for pt in pts:
    P = Point(*pt)
    m0 = real_of(bz_mode(P, 0, lam), bz_mode(P, 0, lam, True))
    for tv, ph in [('1/2', acb(1)), ('1/2', acb('0.6', '0.8')), ('0.49', acb(1)), ('0.51', acb('0.6', '0.8'))]:
        c = acb(arb(1) / 2) * ph if tv == '1/2' else acb(arb(tv)) * ph
        n1 = real_of(null_mode(P, 1, lam), null_mode(P, 1, lam, True), c)
        T = T_of(add(m0, n1), P)[0]
        print('pt r=%.2f  |c1/c0| = %-4s phase %s | T = %s | |T| <= %.1e | ball contains 0: %s' % (
            float(pt[0].mid()), tv, s(ph, 2), s(T, 3), float(abs(T).upper()), T.contains(0)))
