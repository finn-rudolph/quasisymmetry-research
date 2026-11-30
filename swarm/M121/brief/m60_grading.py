"""M121 brief writer: grading lattice and kappa spreads of an M60 core pickle (mod p)."""
import pickle, sys
import sympy
d = pickle.load(open(sys.argv[1], 'rb'))
names = d['names'] + [q for q in d['params'] if q not in d['names']] if 'params' in d else d['names']
polys = d['polys']
n = len(next(iter(polys[0])))
print('names', d['names'], 'params', d.get('params'), 'nvars in exps', n)
diffs = []
for P in polys:
    es = list(P)
    for e in es[1:]:
        diffs.append([a - b for a, b in zip(e, es[0])])
M = sympy.Matrix(diffs)
r = M.rank()
print('rank', r, 'of', n)
for k in M.nullspace():
    k = k * sympy.ilcm(*[x.q for x in k]); print('grading', list(k))
W = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
if W:
    degs = [max(sum(a * b for a, b in zip(W, e)) for e in P) for P in polys]
    spr = [max(sum(a * b for a, b in zip(W, e)) for e in P) - min(sum(a * b for a, b in zip(W, e)) for e in P) for P in polys]
    print('degrees', degs); print('spreads', spr)
