"""R1 (the principal stage-5 ODE) in the real line functions (k, h, a, g)."""
import sys, time, pickle
from tower import *
from realvars import *
R, S, gens = generators(5)
G = {g['name']: g['f'] for g in gens}
E1 = G['D^0_1'] + (R.L0 + R.M0) * G['T^0_1']
assert E1.derivative(R.idx['G5_0']).is_zero() and E1.derivative(R.idx['K5_0']).is_zero()
RR = RealRing(R, 3)
img = RR.images()
e = RR.convert(E1, img)
re, im = RR.reim(e)
print('E1: terms', len(E1), '-> real part terms', len(re), 'imag part terms', len(im))
for nm, f in (('Re E1', re), ('Im E1', im)):
    if f.is_zero():
        print(nm, '= 0'); continue
    c, fs = f.factor()
    print(nm, ': const', c)
    for q, ex in fs:
        s = str(q)
        print('   factor^%d (%d terms): %s' % (ex, len(q), s if len(s) < 1500 else s[:1500] + ' ...'))
V0 = RR.convert(S['V'].get(0, 0), img); Om0 = RR.convert(S['Om'].get(0, 0), img)
print('V00 ->', RR.red(V0).factor()); print('Om00 ->', RR.red(Om0).factor())
