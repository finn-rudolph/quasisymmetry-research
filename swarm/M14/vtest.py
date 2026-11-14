"""First-order FRAME-symmetry test of the tangent directions at the translation-invariant point (M14).

A deformation dn keeps a frame symmetry d_z + eps*eta of n (preserving n, n^flat, volume) to first order iff
  eta in V(n) = {div eta = 0, (sym grad eta) n = 0}   and   d_z dn = -L_eta n.
V(n) jets from M8's zj.build (level Lv: eta degree <= Lv, equations to degree Lv-1).  The test is done on n-jets of
degree <= Dt (well below Lv, to stay clear of the top-degree junk of V(n)).
usage: vtest.py M L Lv Dt
"""
import os
import sys
import numpy as np
from tj import Cols, kernel, rank, rref, P, Jet, S3
from zjet import zjet
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M8'))
from zj import build, Layout  # noqa: E402

M, L, Lv, Dt = (int(a) for a in sys.argv[1:5])
N = max(M, Lv) + 3
SC = '/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad'
K = np.load(f'{SC}/kerz_M{M}_P{P}.npy')
J = zjet(N)
colsL = Cols([-1] + list(range(0, L + 1)))
r, piv, R = rref(K[:colsL.n, :].T.copy())
Tb = R[:r, :].T % P
i_ = np.arange(N + 1)
deg = i_[:, None, None] + i_[None, :, None] + i_[None, None, :]
sel = deg <= Dt


def nvec(nlist):
    return np.concatenate([c.a[sel] for c in nlist]) % P


# V(n) at level Lv
A, lay = build([c for c in J.n], Lv)
KV = kernel(A)
print('V(n) level', Lv, ': matrix', A.shape, 'kernel', KV.shape[1], flush=True)
# L_eta n for each kernel vector
img = []
for j in range(KV.shape[1]):
    eta = [S3.const(0, N) for _ in range(3)]
    for c in range(3):
        for k, m in enumerate(lay.cm):
            v = int(KV[c * lay.nc1 + k, j])
            if v:
                eta[c].a[m] = v
    Ln = []
    for i in range(3):
        s = S3.const(0, N)
        for q in range(3):
            s = s + eta[q] * J.n[i].d(q) - J.n[q] * eta[i].d(q)
        Ln.append(s)
    img.append(nvec(Ln))
img = np.array(img).T % P
print('rank of {L_eta n : eta in V(n)} on n-jets of degree <=', Dt, ':', rank(img.copy()), flush=True)
D = []
for j in range(r):
    Jd = Jet(N)
    colsL.write(Jd, Tb[:, j])
    D.append(nvec([c.d(2) for c in Jd.n]))
D = np.array(D).T % P
Kc = kernel(np.hstack([D, img]) % P)
print('dim T (L-jets):', r, '; dim of tangent directions keeping a FRAME symmetry to first order:',
      rank(Kc[:r, :].copy()) if Kc.shape[1] else 0)
