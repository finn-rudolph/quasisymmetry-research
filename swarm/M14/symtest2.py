"""Refined first-order symmetry tests at a translation-invariant solution (M14).

(a) n-only test: delta keeps a Killing symmetry OF n to first order iff d_z dn + L_eta n = 0 for some Killing eta.
(b) g0 = {kernel vectors with dn = 0 at all levels used} = first-order changes of u alone (frame symmetries of n).
Kernel of the full Jacobian (levels 0..M) is cached in the scratchpad.
usage: symtest2.py M L
"""
import os
import sys
import numpy as np
from tj import Rows, Cols, jacobian, kernel, rank, rref, P, S3, Jet
from zjet import zjet

M = int(sys.argv[1]) if len(sys.argv) > 1 else 11
L = int(sys.argv[2]) if len(sys.argv) > 2 else 5
N = M + 3
SC = '/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad'
fn = f'{SC}/kerz_M{M}_P{P}.npy'
J = zjet(N)
levels = [-1] + list(range(0, M + 1))
cols = Cols(levels)
if os.path.exists(fn):
    K = np.load(fn)
else:
    Jm = jacobian(J, Rows(range(0, M + 1)), cols)
    K = kernel(Jm)
    np.save(fn, K)
colsL = Cols([-1] + list(range(0, L + 1)))
nL = colsL.n
r, piv, R = rref(K[:nL, :].T.copy())
Tb = R[:r, :].T % P
print('M', M, 'L', L, 'dim T', r, flush=True)
isn = np.array([w == 'n' for (w, c, m) in colsL.items])
# (b) u-only directions: tangent vectors with zero n-part (within T)
Kn = kernel(Tb[isn, :].copy())
print('dim of u-only tangent directions (dn = 0 on L-jets):', Kn.shape[1])
# (a) n-only Killing test
cLm1 = Cols([-1] + list(range(0, L)))
isn1 = np.array([w == 'n' for (w, c, m) in cLm1.items])


def lie_n(eta_a, eta_w, Nn):
    x = [S3.var(i, N) for i in range(3)]
    eta = [S3.const(int(eta_a[i]), N) + (x[(i + 2) % 3] * int(eta_w[(i + 1) % 3]) - x[(i + 1) % 3] * int(eta_w[(i + 2) % 3]))
           for i in range(3)]
    out = Jet(N)
    for i in range(3):
        s = S3.const(0, N)
        for j in range(3):
            s = s + eta[j] * Nn[i].d(j)
        out.n[i] = s - (Nn[(i + 2) % 3] * int(eta_w[(i + 1) % 3]) - Nn[(i + 1) % 3] * int(eta_w[(i + 2) % 3]))
    return out


E = []
for k in range(6):
    a = np.zeros(3, dtype=np.int64)
    w = np.zeros(3, dtype=np.int64)
    (a if k < 3 else w)[k % 3] = 1
    E.append(cLm1.read(lie_n(a, w, J.n))[isn1])
E = np.array(E).T % P
print('rank of Killing images of n:', rank(E.copy()))
D = []
for j in range(r):
    Jd = Jet(N)
    colsL.write(Jd, Tb[:, j])
    Jz = Jet(N)
    Jz.n = [c.d(2) for c in Jd.n]
    D.append(cLm1.read(Jz)[isn1])
D = np.array(D).T % P
Kc = kernel(np.hstack([D, E]) % P)
print('dim T_sym(n) (n keeps a Killing symmetry to first order):', rank(Kc[:r, :].copy()) if Kc.shape[1] else 0, 'of', r)
