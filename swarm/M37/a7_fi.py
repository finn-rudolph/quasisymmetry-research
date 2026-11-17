"""M37 a7: do the first integrals separate the points of M36's component Y' ?  (criterion (FI), theorem.md Sec. 3a)
Along an axis all (F,G)-derivatives of H and W at the axis are constant (Lemma C), while the normalised jet moves if
S != 0.  So if the differential of the map
    I = (d/|W|^(2/3), W_G/|W|^(2/3), H_FF/|W|^(2/3), H_GG)        (dilation-invariant first integrals of jet order <= 5)
is injective on T_y N_9 modulo the directions that do not move the 6-jet, no axis arc passes through y.
The script prints the singular values of dI on the kernel of the stage-9 Jacobian (26-dim; 23 directions live in
levels 7-9 and are annihilated).     usage: a7_fi.py jets.npz"""
import sys
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetlib import Solver
from axis import series_from_jet, AxisData

Xs = np.load(sys.argv[1])['X']
sv = Solver(9, 'k'); S = sv.S


def invariants(X):
    R, chi, u = series_from_jet(S, X, 6)
    A = AxisData(R, chi, u)
    V = A.V
    gF = V.grad(A.F); gG = V.grad(A.G); gW = V.grad(A.W); gH = V.grad(A.Hf)
    iW = R.inv(A.W)
    dF = lambda g: R.mul(V.det(g, gG, A.B), iW)
    dG = lambda g: R.mul(V.det(gF, g, A.B), iW)
    W_G = dG(gW); H_F = dF(gH); H_G = dG(gH)
    H_FF = dF(V.grad(H_F)); H_GG = dG(V.grad(H_G))
    W0 = A.W[0]; w23 = abs(W0) ** (2.0 / 3)
    k = A.kappa[0]
    return np.array([-H_F[0] / w23, W_G[0] / w23, H_FF[0] / w23, H_GG[0]]), np.array([A.detQ[0], W0, k])


print('idx | invariants I = (d, W_G, H_FF)/|W|^(2/3), H_GG              | singular values of dI on ker J (largest 4) | rank')
for ix in range(len(Xs)):
    X = sv.polish(Xs[ix].copy())
    null, N, gap = sv.tangent(X)
    I0, aux = invariants(X)
    if null != 26:
        print('%3d | nullity %d (not on Y\'), skipped' % (ix, null)); continue
    eps = 1e-6
    dI = np.zeros((4, null))
    for k in range(null):
        n = N[:, k] / np.linalg.norm(N[:, k])
        Xp = X.copy(); Xp[sv.free] += eps * n
        Xm = X.copy(); Xm[sv.free] -= eps * n
        dI[:, k] = (invariants(Xp)[0] - invariants(Xm)[0]) / (2 * eps)
    svals = np.linalg.svd(dI, compute_uv=False)
    rank = int((svals > 1e-6 * svals[0]).sum())
    print('%3d | %+.5f %+.5f %+.5f %+.5f | %s | %d' % (ix, I0[0], I0[1], I0[2], I0[3], ' '.join('%.2e' % s for s in svals[:4]), rank))
