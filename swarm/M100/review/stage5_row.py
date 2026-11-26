"""Referee of M100: the stage-5 row E4_re21[X^0] of (AX_p) parts (ii) with all five parameters symbolic (pcross,
unpatched, mod 65521): (ii-b) (s0 = n2 = 0), chart B (s0 = nr2 = 0), (ii-a) (s0 = 0).  65519 = -2, 8190 = -1/8,
16380 = -1/4, 32761 = 1/2 mod 65521."""
import sys
from fractions import Fraction
from qslib.engines import pcross
p = 65521
for mode in ('iib', 'chB', 'iia'):
    kw = dict(s0zero=True)
    if mode == 'iib':
        kw['n2zero'] = True
    if mode == 'chB':
        kw['extra_zero'] = ('nr2',)
    par = {k: 'sym' for k in ('h0', 'g0', 's0', 'p0', 'l0')}
    SB, LS, info = pcross.crossing(6, par, p=p, **kw)
    conds = pcross.conditions(SB, LS, 5)
    for n, nm, r, f in conds:
        print(mode, nm, '[X^%d]' % r, '=', f)
    print(mode, 'hh =', info['hh'])
