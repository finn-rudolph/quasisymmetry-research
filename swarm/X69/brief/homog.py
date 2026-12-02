"""X69 brief first test: is the h0 = 0 plane core (core60 pickle) quasi-homogeneous? Null space of the exponent
differences over Q; also the weighted top degrees under the level weights.
usage: homog.py CORE.pkl"""
import sys, pickle
import sympy
D = pickle.load(open(sys.argv[1], 'rb'))
names = D['names']; n = len(names)
print('names', names)
rows = []
for P in D['polys']:
    ex = list(P.keys())
    e0 = ex[0]
    seen = set()
    for e in ex[1:]:
        d = tuple(a - b for a, b in zip(e, e0))
        if d not in seen:
            seen.add(d); rows.append(d)
M = sympy.Matrix(sorted(set(rows)))
print('difference vectors', M.shape)
ns = M.nullspace()
print('null space dimension', len(ns))
for v in ns:
    l = sympy.ilcm(*[x.q for x in v]); v = [int(x * l) for x in v]
    print(dict(zip(names, v)))
