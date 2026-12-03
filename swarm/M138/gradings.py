"""M138: all Z/2 gradings of a kappa-homogenised core60 pickle (null space mod 2 of the exponent differences).
usage: gradings.py CORE.pkl [--w name=w,...]"""
import sys, pickle, argparse, itertools
ap = argparse.ArgumentParser(); ap.add_argument('core')
ap.add_argument('--w', default='s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1,v=1')
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb')); P = C['p']
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
names = list(C['names']) + ['k']; w = [W[x] for x in C['names']] + [1]; n = len(names)
rows = []
for poly in C['polys']:
    ds = {e: sum(x * y for x, y in zip(e, w)) for e in poly}
    top = max(ds.values())
    ex = [tuple(e) + (top - ds[e],) for e, c in poly.items() if c % P]
    for e in ex[1:]:
        rows.append([(x - y) % 2 for x, y in zip(e, ex[0])])
# null space over GF(2)
M = [r[:] for r in rows]; piv = []; r = 0
for c in range(n):
    q = next((i for i in range(r, len(M)) if M[i][c]), None)
    if q is None: continue
    M[r], M[q] = M[q], M[r]
    for i in range(len(M)):
        if i != r and M[i][c]:
            M[i] = [(x ^ y) for x, y in zip(M[i], M[r])]
    piv.append(c); r += 1
free = [c for c in range(n) if c not in piv]
basis = []
for f in free:
    v = [0] * n; v[f] = 1
    for i, c in enumerate(piv):
        v[c] = M[i][f]
    basis.append(v)
print('variables', names)
print('Z/2 gradings: dimension %d' % len(basis))
for v in basis:
    print('  odd:', [x for x, o in zip(names, v) if o])
