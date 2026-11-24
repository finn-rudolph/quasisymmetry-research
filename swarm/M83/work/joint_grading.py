# Last updated 2026-11-23 20:11 by M83 (Claude Fable 5.2)
"""M83: are the K top w-pieces of the stage-10 rows of chart N (plane .ms file, mod p) jointly homogeneous for a
grading with deg h0 = deg g0 = 1, unknown degrees of the five jets and of the piece index (x0)? Exact linear algebra
(sympy) on exponent differences: the kernel of the matrix whose rows are differences of the vectors
(e_h0 + e_g0, e_a2v, e_a3v, e_s1v, e_nr2, e_nr3, i) of the terms of one row (i = piece index < K).
A kernel vector with first entry != 0 is a joint grading: then J_K over the plane is the scaling orbit of J_K over a
line, and special loci are cones (lines through the origin).
usage: joint_grading.py plane_N10.ms w_a2v,..,w_nr3 Kmax"""
import sys
from sympy import Matrix
from qslib import msolve
src = sys.argv[1]; w = [int(x) for x in sys.argv[2].split(',')]; Kmax = int(sys.argv[3])
pi = msolve.parse_input(open(src).read(), src); V = list(pi.variables)
jets = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; ji = [V.index(n) for n in jets]; ih, ig, iz = V.index('h0'), V.index('g0'), V.index('zt')
rows = [d for d in pi.polys if not any(e[iz] for e in d)]
for K in range(1, Kmax + 1):
    diffs = set()
    for d in rows:
        D = max(sum(a * e[i] for a, i in zip(w, ji)) for e in d)
        vecs = []
        for e in d:
            i = D - sum(a * e[j] for a, j in zip(w, ji))
            if i < K: vecs.append((e[ih] + e[ig],) + tuple(e[j] for j in ji) + (i,))
        v0 = vecs[0]
        for v in vecs[1:]:
            df = tuple(a - b for a, b in zip(v, v0))
            if any(df): diffs.add(df)
    M = Matrix(sorted(diffs))
    ns = M.nullspace()
    print('K = %d top pieces: %d difference vectors, rank %d of 7; kernel (deg h0 = deg g0, a2v, a3v, s1v, nr2, nr3, piece index):' % (K, len(diffs), M.rank()))
    for v in ns:
        print('    ', list(v.T))
