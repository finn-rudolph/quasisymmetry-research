import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction
from m40_float import FloatModel, PLIFT
F = FloatModel(9, verbose=False)
Mp = F.Mp
h, g, s = 1, 6, 1
B = Mp.build(h, g, s, verbose=False)
rng = np.random.default_rng(5)
e = np.zeros(len(F.enames))
for i, n in enumerate(F.enames):
    if n[1] in '34':
        e[i] = rng.integers(-2, 3)
X, c = F.jet(h, g, s, e)
point = {n: int(v) % PLIFT for n, v in zip(F.enames, e)}
lab = {}
for st, mon, f in B['inv']:
    v = f.subs(point)
    lab[(st, mon)] = 0 if v.is_zero() else int(v.leading_coefficient())
for (st, mon), cv in zip(F.even_lab, c):
    if st > 7:
        continue
    fr = Fraction(cv).limit_denominator(100000)
    vm = fr.numerator % PLIFT * pow(fr.denominator, -1, PLIFT) % PLIFT
    print(st, mon, 'float %.12g ~ %s; mod p of that: %d; model mod p: %d; equal: %s' % (cv, fr, vm, lab.get((st, mon), 0), vm == lab.get((st, mon), 0)))
