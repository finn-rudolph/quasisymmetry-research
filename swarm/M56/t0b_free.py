"""M56 t0b: which even coordinates are free (absent from the conditions) at slices and with symbolic parameters."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40'))
from m40_engine import Model
import m40_red
p = 67108859
M = Model(p, 9, verbose=False)
for hgs in [(1, 6, 1), (3, 5, 7), (1, 6, 2)]:
    B = M.build(*hgs, verbose=False)
    used = set(B['names'][i] for st, m, f in B['inv'] for i, d in enumerate(f.degrees()) if d)
    Rd = m40_red.reduce_even(B, verbose=False)
    print(hgs, 'unused:', [n for n in B['names'] if n not in used], 'ev', Rd['ev'], 'free', Rd['free'])
B = M.build(0, 0, 0, params={'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}, verbose=False)
names = B['names']
for n in ['e7_4', 'e8_5', 'e8_6', 'e8_1', 'e8_3']:
    i = names.index(n)
    for k, (st, m, f) in enumerate(B['inv']):
        if f.degrees()[i]:
            c = f.derivative(i)
            print(n, 'in condition', k, 'stage', st, 'deg', f.degrees()[i], 'coefficient terms', len(c), 'vars', sorted(set(names[j] for mm in c.monoms() for j, e in enumerate(mm) if e))[:8])
