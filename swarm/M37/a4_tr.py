"""M37 a4: generalised (TR) at the level of the second jet, on M36's real stage-9 jets (component Y').
A stage-10 jet J over a stage-9 jet y gives (M32 Lemma 5 + normal form) a Zariski tangent vector of the variety of
normal-form axis-type stage-9 jets at y whose second-jet part is the velocity
    v(y) = D~ (P, T, u11, u12, u21)/kappa,      D~ = (1/kappa) d/dl along the axis,
a polynomial function of the 3-jet of y.  Necessary for extension (theorem.md Prop. T):
    v(y) in  pi_2(ker J_y)   (J_y = Jacobian of the stage-9 system in the chart kappa = 1; on Y' the image is T_q V', dim 3).
Three components of v are functions of the second jet alone (axis lemma, Lemma H): they fix a unique tangent vector
v_tan of V' (if the 2-plane of the remaining components is transverse to T_q V'); the obstruction is the
"acceleration defect"   a(y) = (D~ s1, D~ s2)(y) - (D~ s1, D~ s2)_tan   in R^2.
usage: a4_tr.py jets.npz"""
import sys
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetlib import Solver, PARNAMES
from axis import series_from_jet, AxisData

Xs = np.load(sys.argv[1])['X']
sv = Solver(9, 'k')
S = sv.S
fidx = {int(i): j for j, i in enumerate(sv.free)}
# linear change of coordinates of the second-jet space: (P,T,u11,u12,u21) -> (a, b, c, s1, s2),
# a = P + s1, b = tau + s2 = (u21 - u12)/2, c = T + s2;  s1 = u11, s2 = (u12 + u21)/2
C = np.array([[1, 0, 1, 0, 0], [0, 0, 0, -0.5, 0.5], [0, 1, 0, 0.5, 0.5], [0, 0, 1, 0, 0], [0, 0, 0, 0.5, 0.5]])
print("idx |   P      T     u11    u12    u21  |   W0    detQ   | null prank | dist(v,TV')/|v| | (D~s1, D~s2) jet     | tangent to V'        | lemma-check")
for ix in range(len(Xs)):
    X = sv.polish(Xs[ix].copy())
    null, N, gap = sv.tangent(X)
    Pm = np.array([N[fidx[sv.par_idx[nm]]] for nm in PARNAMES])           # 5 x null: pi_2(ker J)
    U, svals, _ = np.linalg.svd(Pm, full_matrices=True)
    prank = int((svals > 1e-7 * svals[0]).sum())
    R, chi, u = series_from_jet(S, X, 4)
    A = AxisData(R, chi, u)
    ik = R.inv(A.kappa)
    q = [R.mul(f, ik) for f in (A.P, A.T, A.u11, A.u12, A.u21)]
    v = np.array([R.mul(ik, A.D(f))[0] for f in q])
    P, T, u11, u12, u21 = [f[0] for f in q]
    s1 = u11; s2 = (u12 + u21) / 2; tau = -u12
    pred = np.array([-2 * s2 * (T - tau) + s1 * (P + s1), 2 * (P * s2 - T * s1) + s1 * (tau + s2), 2 * (P * s2 - tau * s1) + s1 * (T + s2)])
    w = C @ v                                   # (a', b', c', s1', s2')
    chk = np.abs(pred - w[:3]).max()
    if np.linalg.norm(v) < 1e-9:
        print('%3d | %+.3f %+.3f %+.3f %+.3f %+.3f | %+.3f %+.4f | %d %d | (S = 0: v = 0)' % (ix, P, T, u11, u12, u21, A.W[0], A.detQ[0], null, prank)); continue
    Tb = U[:, :prank]
    dist = np.linalg.norm(v - Tb @ (Tb.T @ v)) / np.linalg.norm(v)
    # tangent vector of V' with the three known components: solve (C Tb)[:3] x = w[:3]
    M = (C @ Tb)
    xs, *_ = np.linalg.lstsq(M[:3], w[:3], rcond=None)
    wt = M @ xs
    print('%3d | %+.3f %+.3f %+.3f %+.3f %+.3f | %+.3f %+.4f | %d %d | %.3f | %+.4f %+.4f | %+.4f %+.4f | %.0e' % (ix, P, T, u11, u12, u21, A.W[0], A.detQ[0], null, prank, dist, w[3], w[4], wt[3], wt[4], chk))
