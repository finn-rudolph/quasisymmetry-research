"""Referee check of M300 result 0's side observation: the dimension of the Killing family at X64's Killing point.

The lane counts the Killing family (relative equilibria of the rotation) as 8-dimensional in the 16 unknowns and reads
rank 7 as one extra tangent direction.  M126 (Theorem 5(a), Prop. 7.1) counts 9: (K, tau0, Q0, C0, O0) in
C* x R x C^3, and 16 - 7 = 9.  Here, with jet126.py's rows (M126's polynomials only), complexified:
  Killing jets: K(t) = K0 e^{i tau t}, Kb(t) = Kb0 e^{-i tau t}, Q(t) = Q0 e^{2 i tau t}, Qb(t) = Qb0 e^{-2 i tau t},
  g0 = i tau K0 + 2 Kb0 Q0, gb0 = -i tau Kb0 + 2 K0 Qb0; parameters (K0, Kb0, tau, Q0, Qb0) and the 8 constants.
The tangent space of the Killing family is the kernel of (Jacobian of the rows) x (derivative of the parametrisation);
its dimension is compared with the kernel of the full Jacobian (jet126.analyse: tangent space of the solution set).
Usage: swarm/sw run <ID> swarm/M300/review/killing_family.py killing M p [p ...]
"""
import numpy as np
from flint import nmod_mat

import jet126 as J6

if __name__ == '__main__':
    M, L = J6.M, J6.L
    for p in J6.PRIMES:
        ii, init, cv, lab = J6.killing_point(p)
        R = J6.Ring(p, ii)
        base, cv = J6.run(R, init, cv, lab, solve_level4=False)
        G, C = J6.build(R, base, cv)
        Jm, vals, labels = J6.rows_of(R, G, C)
        K0, Kb0, Q0, Qb0 = base['K0'], base['Kb0'], base['q'][0], base['qb'][0]
        tau = 1                                   # X64's point: K' = i K
        assert (base['g0'] - (ii * tau * K0 + 2 * Kb0 * Q0)) % p == 0
        # check the base series is a Killing series
        fac = [1]
        for j in range(1, L + 1):
            fac.append(fac[-1] * j % p)
        ok = all(base['q'][j] == Q0 * pow(2 * ii * tau, j, p) * pow(fac[j], -1, p) % p for j in range(L)) and \
            all(base['qb'][j] == Qb0 * pow(-2 * ii * tau, j, p) * pow(fac[j], -1, p) % p for j in range(L))
        # parametrisation: (K0, Kb0, tau, Q0, Qb0, 8 constants) -> NU unknowns
        NPAR = 5 + 8
        Dm = np.zeros((J6.NU, NPAR), dtype=object)
        Dm[0, 0] = 1
        Dm[1, 1] = 1
        Dm[2, 0], Dm[2, 1], Dm[2, 2], Dm[2, 3] = ii * tau, 2 * Q0, ii * K0, 2 * Kb0
        Dm[3, 1], Dm[3, 0], Dm[3, 2], Dm[3, 4] = -ii * tau, 2 * Qb0, -ii * Kb0, 2 * K0
        for j in range(L):
            fi = pow(fac[j], -1, p)
            Dm[J6.IQ + j, 3] = pow(2 * ii * tau, j, p) * fi
            Dm[J6.IQ + j, 2] = Q0 * j * pow(2 * ii, j, p) * pow(tau, max(j - 1, 0), p) * fi if j else 0
            Dm[J6.IQB + j, 4] = pow(-2 * ii * tau, j, p) * fi
            Dm[J6.IQB + j, 2] = Qb0 * j * pow(-2 * ii, j, p) * pow(tau, max(j - 1, 0), p) * fi if j else 0
        for i, c in enumerate(J6.CN):
            Dm[J6.IC[c], 5 + i] = 1
        JD = (np.array(Jm, dtype=object).dot(Dm)) % p
        mat = nmod_mat(JD.shape[0], NPAR, [int(v) for v in JD.flatten()], p)
        kf = NPAR - mat.rank()
        full = nmod_mat(Jm.shape[0], J6.NU, [int(v) for v in Jm.flatten()], p)
        X, nul = full.nullspace()
        # the parametrisation is an immersion: rank of Dm
        rD = nmod_mat(J6.NU, NPAR, [int(v) % p for v in Dm.flatten()], p).rank()
        print('p = %d, M = %d: base series is a Killing series: %s; rows nonzero at the point: %d; parametrisation rank %d of %d;'
              ' Killing family tangent dimension %d (complex; with hFFF); solution-set tangent dimension (full kernel) %d'
              % (p, M, ok, sum(1 for v in vals if v), rD, NPAR, kf, nul), flush=True)
