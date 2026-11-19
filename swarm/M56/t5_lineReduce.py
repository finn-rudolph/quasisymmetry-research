"""M56 t5: reduce_even with ONE symbolic line parameter: is the reduced system still 5 x 5?"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40'))
from m40_engine import Model
import m40_red
p = 67108859
M = Model(p, 9, verbose=False)
for base, d in [((1, 6, 0), (0, 0, 1)), ((1, 6, 1), (0, 0, 1)), ((1, 6, 0.6), (1, -3, 0)), ((1, 6, 0.6), (1, 0, 0)), ((1, 6, 0.6), (0, 1, 0))]:
    from fractions import Fraction
    B = M.build(*[Fraction(b).limit_denominator(100) for b in base], params={'tt': d}, verbose=False)
    Rd = m40_red.reduce_even(B, verbose=False)
    print(base, d, 'ev', Rd['ev'], 'n eq', len(Rd['inv']), 'terms', [len(f) for f in Rd['inv']], 'free', Rd['free'], 'esub terms', sum(len(Rd['esub'][B['names'].index(n)]) for n in Rd['elim']), flush=True)
