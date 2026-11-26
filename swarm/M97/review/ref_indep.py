"""Referee of M97: the implication "Z_0 empty => (AX0)(i) at stage 10" in M40's model at g = 0, checked at a third
prime with code independent of prior/z0_build.py.  (a) The stage-<=9 invariant rows of Model(p, 10) equal those of
Model(p, 9) (so the stage-9 truncation of a stage-10 jet is a stage-9 jet); (b) which stage-10 rows involve level-9
coordinates; (c) M63's F1..F4 (raw row combinations) composed with the constant-pivot substitution of the stage-9
system (m40_red.reduce_even) involve no free and no level-9 coordinate; (d) the same at sample points: F_i o esub at
random (ev, h, s) with two independent random choices of the free and level-9 coordinates.
usage: swarm/sw run M97 swarm/M97/review/ref_indep.py P NPOINTS
Last updated 2026-11-26 14:47 by the referee of M97 (Claude Opus 5.5)
"""
import os, sys, time, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from m40_engine import Model
import m40_red

p, NPT = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
PAR = {'hh': (1, 0, 0), 'ss': (0, 0, 1)}
M9, M10 = Model(p, 9, verbose=False), Model(p, 10, verbose=False)
B9 = M9.build(0, 0, 0, params=PAR, verbose=False)
B10 = M10.build(0, 0, 0, params=PAR, verbose=False)
assert M9.validate(B9, verbose=False) and M10.validate(B10, verbose=False)
c9, c10 = B9['ctx'], B10['ctx']
n9, n10 = list(c9.names()), list(c10.names())
print('names: stage 9 %d, stage 10 %d; stage-9 names all at stage 10: %s' % (len(n9), len(n10), all(n in n10 for n in n9)))


def to10(f):
    idx = [n10.index(n) for n in n9]
    d = {}
    for mon, c in f.to_dict().items():
        e = [0] * len(n10)
        for j, ej in enumerate(mon):
            e[idx[j]] += ej
        d[tuple(e)] = c
    return c10.from_dict(d)


r9 = {(st, tuple(int(x) for x in mon)): to10(f) for st, mon, f in B9['inv']}
r10 = {(st, tuple(int(x) for x in mon)): f for st, mon, f in B10['inv'] if st <= 9}
same = set(r9) == set(r10) and all((r9[k] - r10[k]).is_zero() for k in r9)
print('(a) stage-<=9 rows: %d at stage 9, %d at stage 10; identical: %s' % (len(r9), len(r10), same), flush=True)
lev = lambda n: int(n[1]) if n[0] == 'e' else None
rows10 = {tuple(int(x) for x in mon): f for st, mon, f in B10['inv'] if st == 10}
for mon, f in sorted(rows10.items()):
    l9 = [n for n, d in zip(n10, f.degrees()) if d and lev(n) == 9]
    print('(b) stage-10 row x^%d y^%d z^%d: level-9 coordinates %s' % (mon + (l9 or 'none',)), flush=True)
G = dict(zip(n10, c10.gens()))
hh, ss = G['hh'], G['ss']
R3 = rows10[(3, 0, 3)]
F = [rows10[(1, 0, 5)], rows10[(1, 1, 4)], 3 * R3 + rows10[(1, 2, 3)],
     rows10[(3, 1, 2)] + rows10[(1, 3, 2)] - 12 * (hh + 2 * ss) * R3]
Rd = m40_red.reduce_even(B9, verbose=False)
imgs = list(c10.gens())
for i, n in enumerate(n9):
    if n in Rd['elim']:
        imgs[n10.index(n)] = to10(Rd['esub'][i])
Fc = [f.compose(*imgs) for f in F]
allowed = set(Rd['ev']) | {'hh', 'ss'}
print('(c) reduce_even: eliminated %s; free %s; ev %s' % (Rd['elim'], Rd['free'], Rd['ev']), flush=True)
for i, f in enumerate(Fc):
    used = [n for n, d in zip(n10, f.degrees()) if d]
    print('(c) F%d o esub: %d terms; variables outside ev + (h, s): %s'
          % (i + 1, len(f), [n for n in used if n not in allowed] or 'none'), flush=True)
rnd = random.Random(2026)
other = [n for n in n10 if n not in allowed]
bad = 0
for k in range(NPT):
    base = {n: rnd.randrange(p) for n in allowed}
    vals = []
    for trial in range(2):
        v = dict(base)
        v.update({n: rnd.randrange(p) for n in other})
        pt = [v[n] for n in n10]
        vals.append([int(f(*pt)) if hasattr(f, '__call__') else None for f in Fc])
    bad += vals[0] != vals[1]
    print('(d) point %d: F1..F4 o esub with two random fibre/level-9 choices: %s %s' % (k, vals[0], 'equal' if vals[0] == vals[1] else 'DIFFERENT %s' % vals[1]), flush=True)
print('done: %s (%.1fs)' % ('consistent' if same and not bad else 'INCONSISTENT', time.time() - t0), flush=True)
