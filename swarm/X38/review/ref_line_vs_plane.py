# Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)
"""Compare a freshly computed vertical-line denominator with the cluster's bivariate D restricted there.

Usage: python swarm/X38/review/ref_line_vs_plane.py P ORDER LINE_D_FILE X
LINE_D_FILE: 'Last updated' line, 'P <p>', coefficient line (low to high) of the line denominator in s,
as written by X38's plane_samples.sample at g = X (a value that is not one of the campaign's nodes).
"""
import hashlib, sys
import numpy as np
from flint import nmod_poly
P, order, f, x = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
path = 'swarm/X38/work/cluster_copy/%d/%s/D.npz' % (P, order)
print('D.npz sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
z = np.load(path); assert int(z['P']) == P
D = z['D'].astype(object)                      # D[i, j]: coefficient of g^i s^j
pw = [pow(x, i, P) for i in range(D.shape[0])]
restricted = nmod_poly([int(sum(int(D[i, j]) * pw[i] for i in range(D.shape[0]) if D[i, j]) % P)
                        for j in range(D.shape[1])], P)
lines = open(f).read().splitlines()[1:]
assert lines[0] == 'P %d' % P
line = nmod_poly(list(map(int, lines[1].split())), P)
mon = lambda q: q * pow(int(q.coeffs()[-1]), -1, P)
print('restricted degree', restricted.degree(), 'line degree', line.degree(),
      'equal up to scalar', mon(restricted) == mon(line))
assert mon(restricted) == mon(line)
