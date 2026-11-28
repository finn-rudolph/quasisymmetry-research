# Last updated 2026-11-28 01:31 by M114 (Claude Opus 5.5)
"""M114 helper: which unknowns occur linearly with a constant coefficient in the engine's conditions (pivot search)."""
import sys
from fractions import Fraction as Fr
from qslib.engines.pcross import crossing, conditions
L = int(sys.argv[1])
par = dict(h0=Fr(-3, 2), g0=Fr(7, 3), s0=Fr(2, 5), p0=Fr(5, 4), l0=Fr(-1, 3))
SB, LS, info = crossing(L, par, p=None)
names = info['names']
for n, nm, r, f in conditions(SB, LS, L):
    lin = []
    for i, v in enumerate(names):
        if f.degrees()[i] == 1:
            d = f.derivative(i)
            if d.total_degree() <= 0:
                lin.append(v)
    used = [names[i] for i, dg in enumerate(f.degrees()) if dg]
    print(nm, r, len(f), 'terms; linear with constant coefficient:', lin, '; max-order unknowns:', used[-6:])
