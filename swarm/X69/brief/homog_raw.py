"""X69 brief: quasi-homogeneity of the raw qexp export (null space of exponent differences)."""
import sys, os
sys.path.insert(0, 'swarm/M31')
import qexp, sympy
ctxq, names, conds, meta = qexp.load(sys.argv[1])
print('names', names, 'conds', len(conds))
rows = set()
for c in conds:
    d = c[2].to_dict()
    ex = list(d.keys()); e0 = ex[0]
    for e in ex[1:]:
        rows.add(tuple(a - b for a, b in zip(e, e0)))
M = sympy.Matrix(sorted(rows))
ns = M.nullspace()
print('diff vectors', M.shape, 'null space dim', len(ns))
for v in ns:
    l = sympy.ilcm(*[x.q for x in v]); print(dict(zip(names, [int(x * l) for x in v])))
