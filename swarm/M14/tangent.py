"""Tangent space of the formal solution variety at an exact solution jet (M14).

Linearise ALL equations of levels 0..M in ALL unknowns (u_0, X_0..X_M) at the jet of a known solution; the kernel
projected to the unknowns of levels <= L (L < M) is the Zariski tangent space of {L-jets extendable to level M}.
usage: tangent.py family M   (family in zfam, pinch, beltrami, p1prime)
"""
import sys
import numpy as np
from tj import Rows, Cols, jacobian, residual, kernel, rank, P
import families
from zjet import zjet

fam = sys.argv[1] if len(sys.argv) > 1 else 'zfam'
M = int(sys.argv[2]) if len(sys.argv) > 2 else 6
N = M + 3
J = zjet(N) if fam == 'zfam' else getattr(families, fam)(N)
rows = Rows(range(0, M + 1))
print(fam, 'M', M, 'residual nonzero:', int(np.count_nonzero(residual(J, rows))))
levels = [-1] + list(range(0, M + 1))
cols = Cols(levels)
Jm = jacobian(J, rows, cols)
K = kernel(Jm)
print('Jacobian', Jm.shape, 'kernel', K.shape[1], flush=True)
# projections onto levels <= L
bounds = []
cnt = 0
for l in levels:
    cnt += Cols([l]).n
    bounds.append(cnt)
out = []
for i, l in enumerate(levels):
    out.append(rank(K[:bounds[i], :].copy()))
print('tangent dims of L-jets (L = -1 (u_0), 0, 1, ..):', out)
print('increments:', [out[0]] + [out[i] - out[i - 1] for i in range(1, len(out))])
