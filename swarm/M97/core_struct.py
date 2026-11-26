"""M97: structure of the Z_0 core (z0lib.load): degrees per variable, and the lattice of weight vectors w with every
equation (and F1..F4, kappa_6, e3_3) w-homogeneous (a grading would let h = 1 be fixed: one parameter less).
usage: swarm/sw run M97 swarm/M97/core_struct.py swarm/M97/scratch/z0_P.pkl
Last updated 2026-11-26 11:25 by M97 (Claude Opus 5.5)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prior'))
import z0lib
from sympy import Matrix

C = z0lib.load(sys.argv[1], verbose=False)
names, core, FUN = C['names'], C['core'], C['FUN']
vs = sorted({names[j] for f in core + FUN for j, d in enumerate(f.degrees()) if d}, key=names.index)
ix = [names.index(n) for n in vs]
print('variables', vs)
for lab, f in [('c%d' % k, f) for k, f in enumerate(core)] + list(zip(z0lib.LAB, FUN)):
    print('%-4s %6d terms, total degree %2d, degrees %s' % (lab, len(f), f.total_degree(),
          [f.degrees()[i] for i in ix]))
# grading: for every polynomial, differences of exponent vectors annihilate w
rows = []
for f in core:
    mons = [tuple(m[i] for i in ix) for m in f.monoms()]
    m0 = mons[0]
    for m in mons[1:]:
        rows.append([a - b for a, b in zip(m, m0)])
M = Matrix(rows)
ns = M.nullspace()
print('core: rank of exponent differences %d of %d variables; gradings (nullspace) %s' % (M.rank(), len(vs),
      [list(v.T) for v in ns]))
for lab, f in zip(z0lib.LAB, FUN):
    mons = [tuple(m[i] for i in ix) for m in f.monoms()]
    R = Matrix([[a - b for a, b in zip(m, mons[0])] for m in mons[1:]])
    print('  %s alone: rank %d' % (lab, R.rank()))
