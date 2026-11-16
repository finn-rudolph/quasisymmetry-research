"""Degrees of the slice conditions in each core variable (generic slice)."""
import sys, time, random
from slice import *
L = int(sys.argv[1]) if len(sys.argv) > 1 else 9
p = 65521
random.seed(1)
h0, a0, g0, s0 = [random.randrange(2, 30) for _ in range(4)]
E = setup(p, L, h0, a0, g0, s0, verbose=False)
wt = {'k1': 2, 'h1': 2, 'k2': 3, 'h2': 3, 'g1': 3, 'k3': 4, 'g2': 4, 'h3': 4}
for w in range(5, L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    for st, f in E.conditions:
        if st != w: continue
        dg = dict(zip(E.names, f.degrees()))
        ws = set()
        for m in f.monoms():
            ws.add(sum(e * wt.get(n, 0) for e, n in zip(m, E.names)))
        print('stage', st, 'terms', len(f), 'degrees', {n: dg[n] for n in E.core if dg[n]}, 'max weight', max(ws), 'min weight', min(ws))
print('pending', E.pending)
