"""M37 a9: check of Lemma H (vii), P + i T = i (z' - z^2 - d)/(2y), and of (vi), tau = (x' - d - |z|^2)/(2y), on M36's
certified jets (hyperbolic and elliptic), with all quantities from their definitions (axis.py)."""
import sys, json
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetsys import JetSys
from axis import series_from_jet, AxisData
for fn in ('swarm/M36/runs/real_jet9_a.json', 'swarm/M36/runs/real_jet9_ell.json'):
    J = json.load(open(fn)); S = JetSys(J['L']); X = S.zero()
    for k, val in J['chi'].items():
        X[S.ic[tuple(int(a) for a in k.split(','))]] = float(val)
    for c in range(3):
        for k, val in J['u'][c].items():
            X[S.iu[c][tuple(int(a) for a in k.split(','))]] = float(val)
    R, chi, u = series_from_jet(S, X, 5)
    A = AxisData(R, chi, u)
    x = A.P + A.s1; y = A.T - A.tau
    for k in range(3):
        z = x[0] + 1j * y[0]; zp = A.D(x)[0] + 1j * A.D(y)[0]; d = A.detQ[0]
        lhs = A.P[0] + 1j * A.T[0]; rhs = 1j * (zp - z * z - d) / (2 * y[0])
        tau_f = (A.D(x)[0] - d - abs(z) ** 2) / (2 * y[0])
        print('%s, D^%d: |P + iT - i(z\' - z^2 - d)/(2y)| = %.1e, tau - formula = %+.1e, z\' - 2iy(s1 + i s2) = %.1e' % (fn.split('/')[-1], k, abs(lhs - rhs), A.tau[0] - tau_f, abs(zp - 2j * y[0] * (A.s1[0] + 1j * A.s2[0]))))
        # differentiate everything once along the axis for the next round
        A.P, A.T, A.tau, A.s1, A.s2, A.detQ = (A.D(f) for f in (A.P, A.T, A.tau, A.s1, A.s2, A.detQ))
        x = A.D(x); y = A.D(y)
        if k == 0:
            break
