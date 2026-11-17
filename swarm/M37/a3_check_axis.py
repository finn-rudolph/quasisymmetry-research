"""M37 a3: machine check of the invariant form of the axis lemma (NOTES item 1) and of the first integrals on M36's
real stage-9 jet (70-digit jet, read as float64) and on the float samples.
  (i)   F, W, det Q constant along the axis (D = 0), to the order the jet determines;
  (ii)  kappa' = -B0 kappa s1, z' = 2 i Im z (s1 + i s2) with z = (P + B0 s1) + i (T - tau)   [M32 Lemma 2 (b),(c),(e),(f)];
  (iii) tau = -B0 u12, W = -4 F0^3 kappa^2 (T - tau), det Q = -(T-tau)(T+tau+2 B0 s2) - (P + B0 s1)^2.
usage: a3_check_axis.py [json jet]"""
import sys, json
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetsys import JetSys
from axis import series_from_jet, AxisData

fn = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M36/runs/real_jet9_a.json'
J = json.load(open(fn))
L = J.get('L', 9)
S = JetSys(L)
X = S.zero()
for k, val in J['chi'].items():
    X[S.ic[tuple(int(a) for a in k.split(','))]] = float(val)
for c in range(3):
    for k, val in J['u'][c].items():
        X[S.iu[c][tuple(int(a) for a in k.split(','))]] = float(val)
print('jet: L = %d, %d coefficients, max |residual| (float64) = %.2e' % (L, len(X), np.abs(S.residual(X)).max()))
d = 6
R, chi, u = series_from_jet(S, X, d)
A = AxisData(R, chi, u)
v = lambda f: f[0]
print('second jet: P %.6f T %.6f u11 %.6f u12 %.6f u21 %.6f kappa %.6f tau %.6f B0 %.6f' % (v(A.P), v(A.T), v(A.u11), v(A.u12), v(A.u21), v(A.kappa), v(A.tau), v(A.B0)))
print('  u22 + u11 = %.2e, tau + B0 u12 = %.2e' % (v(A.u22) + v(A.u11), v(A.tau) + v(A.B0) * v(A.u12)))
print('  W = %.8f, -4 F^3 kappa^2 (T - tau) = %.8f' % (v(A.W), -4 * v(A.F) ** 3 * v(A.kappa) ** 2 * (v(A.T) - v(A.tau))))
x = A.P + R.mul(A.B0, A.s1); y = A.T - A.tau
dq = -R.mul(y, A.T + A.tau + 2 * R.mul(A.B0, A.s2)) - R.mul(x, x)
print('  det Q (from grad psi = B x u) = %.8f, formula = %.8f;  Q = [[%.5f, %.5f],[%.5f, %.5f]]' % (v(A.detQ), v(dq), v(A.Qnn), v(A.Qnb), v(A.Qbn), v(A.Qbb)))
print('first integrals: D^k at the point, k = 1..3')
for nm, f in (('F', A.F), ('W', A.W), ('detQ', A.detQ), ('kappa^2 (T-tau)', R.mul(R.mul(A.kappa, A.kappa), y))):
    print('  %-16s' % nm, ' '.join('%+.2e' % v(A.Dk(f, k)) for k in (1, 2, 3)))
print('axis lemma (residuals of the ODEs, and of their first D-derivative):')
e_b = A.D(A.kappa) + R.mul(R.mul(A.B0, A.kappa), A.s1)
e_x = A.D(x) + 2 * R.mul(R.mul(A.B0, A.s2), y)
e_y = A.D(y) - 2 * R.mul(R.mul(A.B0, A.s1), y)
for nm, f in (("kappa' + B0 kappa s1", e_b), ("x' + 2 B0 s2 y", e_x), ("y' - 2 B0 s1 y", e_y)):
    print('  %-22s %+.2e   D: %+.2e' % (nm, v(f), v(A.D(f))))
