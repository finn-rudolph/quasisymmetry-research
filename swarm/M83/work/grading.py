# Last updated 2026-11-23 18:47 by M83 (Claude Fable 5.2)
"""M83: all gradings (weights on h0, g0 and the jet unknowns) for which every polynomial of M52's symbolic core is
homogeneous: the kernel of the matrix of exponent differences (sympy, exact).
usage: grading.py [stage]"""
import sys, json
from sympy import Matrix
d = json.load(open('swarm/M52/work/core_iia_L10_nr2_top_allow.json'))
stage = sys.argv[1] if len(sys.argv) > 1 else '10'
names = d['names']; print('names', names, '| keys', [k for k in d if k != 'names'])
P = d['stage' + stage]['polys']
rows = []
for poly in P:
    e0 = poly[0][0]
    for m, c in poly[1:]:
        diff = [a - b for a, b in zip(m, e0)]
        if any(diff): rows.append(diff)
M = Matrix(rows)
print('stage', stage, ':', len(P), 'polys,', len(rows), 'difference rows; rank', M.rank(), 'of', len(names))
for v in M.nullspace():
    print('  grading:', dict(zip(names, list(v.T))))
print('term counts', [len(p) for p in P])
