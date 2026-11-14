"""P1's rank criterion at helical VACUUM jets whose base point approaches a critical line of the helical flux:
psi_h = a(r) + delta h(r) cos(m xi), base point (r0, xi=0), d_r psi_h = a1 + delta h1 = eps -> 0 (critical line at
eps = 0; O- or X-type depending on signs).  Question: does rank M_6 stay 163 (jet in R) as the point approaches the
critical line, i.e. is 'near an axis' by itself a reason for the jet to lie in Z?   usage: near_axis_rank.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
from fractions import Fraction as Fr
from seed_helical import helical_seed
from turning import report
from rigid_rank import load_lin

lin_fun, keys = load_lin()
k, Ch, m, r0, h1 = '3/5', '7/5', 2, '9/10', '1/2'
for delta, h0 in (('1/30', '1'), ('1/30', '-1')):
    for eps in ('1/10', '1/1000', '1/100000'):
        a1 = str(-Fr(delta) * Fr(h1) + Fr(eps))
        bg = None
        for sgn in (1, -1):
            try:
                bg = helical_seed(10, k, Ch, '0', m, delta, r0, a1, h0, h1, sgn=sgn, verbose=False); break
            except AssertionError:
                pass
        print(f"delta={delta} h0={h0} eps={eps}: seed {'ok' if bg is not None else 'FAILED'}", flush=True)
        if bg is not None:
            report(bg, 6, lin_fun, keys, Nmin=6)
