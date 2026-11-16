"""Symbolic coefficient rows of the stage-5 and stage-6 equations (factorised)."""
import sys, time
from tower import *
R, S, gens = generators(6)
eqs = prolong(R, gens, 6, conj=False)
def short(f, n=260):
    c, fs = f.factor()
    s = str(c) + ' * ' + ' * '.join('(%s)^%d' % (str(g), e) if e > 1 else '(%s)' % str(g) for g, e in fs) if not f.is_zero() else '0'
    return s if len(s) <= n else s[:n] + ' ... [%d terms]' % len(f)
for s in (5, 6):
    tv = stage_vars(R, s)
    for nm, f in eqs[s]:
        print('== stage', s, nm, 'terms', len(f))
        for i in tv:
            c = f.derivative(i)
            print('    d/d%-5s = %s' % (R.names[i], short(c)))
print('V00 =', short(S['V'].get(0, 0)))
print('Om00 =', short(S['Om'].get(0, 0)))
