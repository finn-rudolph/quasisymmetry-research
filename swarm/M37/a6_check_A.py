"""M37 a6: check of the formula of theorem.md Sec. 4 for the strain-maximum condition,
    A = kappa^2 D(E/kappa^2) = 2 S : d_z S + 2 s1 E   (E = S:S, normal form kappa = 1, F0 = 1),
and of E = 2 (s1^2 + s2^2), on M36's real stage-9 jets (series arithmetic vs. direct tensor formula from the coefficients).
Also prints A and D^2(E/kappa^2) on the jets (signs).   usage: a6_check_A.py jets.npz"""
import sys
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetlib import Solver
from axis import series_from_jet, AxisData

Xs = np.load(sys.argv[1])['X']
sv = Solver(9, 'k'); S = sv.S
E3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
add = lambda a, b: tuple(i + j for i, j in zip(a, b))
print('idx |  A (series)   A (formula)  | E - 2(s1^2+s2^2) | D^2(E/kappa^2)')
for ix in range(len(Xs)):
    X = sv.polish(Xs[ix].copy())
    R, chi, u = series_from_jet(S, X, 5)
    A = AxisData(R, chi, u)
    V = A.V
    N = A.N
    Sm = [[(N[i][j] + N[j][i]) * 0.5 for j in range(3)] for i in range(3)]
    E = sum(R.mul(Sm[i][j], Sm[i][j]) for i in range(3) for j in range(3))
    phi = R.mul(E, R.inv(R.mul(A.kappa, A.kappa)))
    A_series = A.D(phi)[0] * A.kappa[0] ** 2
    # direct formula from the coefficients: S_ij(0) = (d_j u_i + d_i u_j)/2, d_z S_ij(0) = (d_z d_j u_i + d_z d_i u_j)/2
    N0 = np.array([[X[S.iu[i][E3[j]]] for j in range(3)] for i in range(3)])
    dzN = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            m = add(E3[j], E3[2])
            dzN[i, j] = X[S.iu[i][m]] * (2 if j == 2 else 1)
    S0 = (N0 + N0.T) / 2; dzS = (dzN + dzN.T) / 2
    A_formula = 2 * (S0 * dzS).sum() + 2 * S0[0, 0] * (S0 * S0).sum()
    d2 = A.Dk(phi, 2)[0]
    print('%3d | %+.6e %+.6e | %+.1e | %+.3e' % (ix, A_series, A_formula, E[0] - 2 * (A.s1[0] ** 2 + A.s2[0] ** 2), d2))
