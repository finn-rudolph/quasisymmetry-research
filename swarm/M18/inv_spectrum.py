"""M18: singular spectrum of the invariant Jacobian at a saved invariant jet (apolar scaling), tangent dimension
and the projections of the tangent space onto levels <= K.  usage: inv_spectrum.py file.npy L"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, args = sys.argv[:1], sys.argv[1:]
from inv_cont import masks, apolar
from vj import Stage
X = np.load(args[0]); L = int(args[1])
S = Stage(L, None); cm, rm = masks(S); cs, rs = apolar(S)
J = S.jacobian(X)[np.ix_(rm, cm)]
Js = (rs[rm][:, None] * J) * cs[cm][None, :]
U, s, Vt = np.linalg.svd(Js)
s = s / s[0]
print("residual all rows:", np.abs(S.residual(X)).max())
print("smallest 14 singular values / s0:", " ".join(f"{v:.1e}" for v in s[-14:]))
for cut in (1e-8, 1e-10, 1e-12, 1e-13):
    r = int((s > cut).sum()); print(f"cut {cut:.0e}: rank {r}, dim T = {cm.sum() - r}")
r = int((s > 1e-12).sum())
N = Vt[r:].T * cs[cm][:, None]                 # tangent basis (unscaled coordinates)
lev = S.collev[cm]
print("projections of T onto levels <= K:", [int(np.linalg.matrix_rank(N[lev <= K], tol=1e-9 * np.abs(N).max())) for K in range(1, L + 1)])
