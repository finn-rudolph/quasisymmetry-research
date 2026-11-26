import pickle, os, sys
from fractions import Fraction
ROOT = os.getcwd()
Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
names = Q['names']; ix = {n: i for i, n in enumerate(names)}
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
def mono(m):
    return '*'.join('%s^%d' % (names[i], e) if e > 1 else names[i] for i, e in enumerate(m) if e) or '1'
def show(d, maxterms=10):
    it = sorted(d.items(), key=lambda t: (sum(t[0]), t[0]))
    return ' + '.join('%s*%s' % (c, mono(m)) for m, c in it[:maxterms]) + (' ... (%d terms)' % len(d) if len(d) > maxterms else '')
SB = ['e5_1', 'e6_2', 'e7_1']
for lab in Q['inv_labels']:
    d = Q['inv'][lab]
    d = {m: c for m, c in d.items() if not any(m[ix[f]] for f in FREE)}
    print('== row', lab, 'terms', len(d), 'max level var:', max(names[i] for m in d for i, e in enumerate(m) if e and i < 33))
    for v in SB:
        i = ix[v]
        degs = sorted(set(m[i] for m in d))
        if degs == [0]:
            continue
        # coefficient of v^1
        co = {}
        for m, c in d.items():
            if m[i] >= 1:
                mm = list(m); mm[i] -= 1; co[tuple(mm)] = co.get(tuple(mm), 0) + c
        ng = sum(1 for m in co if m[ix['pg']] == 0)
        print('   ', v, 'degrees', degs, '| d/d%s:' % v, show(co, 8), '| terms without pg:', ng)
