"""Symbolic coefficient rows of the stage-5 and stage-6 equations (factorised)."""
import sys, time
from tower import *
L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
R, S, gens = generators(L)
eqs = prolong(R, gens, L, conj=False)
def short(f, n=230):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    s = str(c) + ' * ' + ' * '.join('(%s)^%d' % (str(g), e) if e > 1 else '(%s)' % str(g) for g, e in fs)
    return s if len(s) <= n else s[:n] + ' ... [%d terms, %d factors]' % (len(f), len(fs))
for s in range(5, L + 1):
    tv = stage_vars(R, s)
    for nm, f in eqs[s]:
        if s > 5 and nm.endswith("'"): continue
        print('== stage', s, nm, 'terms', len(f))
        for i in tv:
            c = f.derivative(i)
            print('    d/d%-5s = %s' % (R.names[i], short(c)))
print('V00 =', short(S['V'].get(0, 0)))
print('Om00 =', short(S['Om'].get(0, 0)))
