"""Linear rank (over F_p) of the slice conditions at each nominal stage."""
import sys, time, random
from slice import *
from flint import nmod_mat
L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
p = 65521
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
h0, a0, g0, s0 = [random.randrange(2, 30) for _ in range(4)]
E = setup(p, L, h0, a0, g0, s0, verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
    E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    for stg in sorted(set(st for st, f in E.conditions)):
        fs = [f for st, f in E.conditions if st <= stg]
        mons = sorted(set(m for f in fs for m in f.monoms()))
        ix = {m: i for i, m in enumerate(mons)}
        M = nmod_mat(len(fs), len(mons), p)
        for r, f in enumerate(fs):
            for m, c in f.to_dict().items():
                M[r, ix[m]] = int(c)
        if stg == w:
            print('nominal stage', w, ': conditions up to stage %d: %d, linear rank %d' % (stg, len(fs), M.rank()))
