"""T8: two_step.md Proposition on special (non-generic) direction 2-jets satisfying (1):
B = (t1, t2, 1) in coordinates (x, y, s), t = M X + k s + T(X) + s N X + c s^2, k = (kappa, 0).
Claim: degree-m initial terms extending two degrees vanish for m >= 4 iff sigma = M11-M22+i(M12+M21) != 0 and
Gamma = e2.(2c + (M+M^T)k) != 0 (only these matter). Probe sparse / degenerate choices of the other data."""
import sys, json
sys.path.insert(0, 'swarm/X79/review/core')
from vjet import Ring
from t5_prolong import ext_dim
p = 40009


def field(R, kappa, M, T, N, c):
    x, y, s = R.var(0), R.var(1), R.var(2)
    (m11, m12), (m21, m22) = M
    def quad(coefs):  # coefs for x^2, xy, y^2
        return (coefs[0] * R.mul(x, x) + coefs[1] * R.mul(x, y) + coefs[2] * R.mul(y, y)) % p
    (n11, n12), (n21, n22) = N
    t1 = (m11 * x + m12 * y + kappa * s + quad(T[0]) + R.mul(s, (n11 * x + n12 * y) % p) + c[0] * R.mul(s, s)) % p
    t2 = (m21 * x + m22 * y + quad(T[1]) + R.mul(s, (n21 * x + n22 * y) % p) + c[1] * R.mul(s, s)) % p
    return [t1, t2, R.const(1)]


cases = [
    ('pure trace-free sym M, rest 0, c2=1', 1, ((1, 0), (0, -1)), ((0, 0, 0), (0, 0, 0)), ((0, 0), (0, 0)), (0, 1)),
    ('M = rotation+shear, T=N=0, c=0 (Gamma from M)', 1, ((0, 1), (0, 0)), ((0, 0, 0), (0, 0, 0)), ((0, 0), (0, 0)), (0, 0)),
    ('M skew + diag shear, N skew, T random', 2, ((3, -1), (1, 1)), ((1, 2, 3), (4, 5, 6)), ((0, 1), (-1, 0)), (5, 7)),
    ('M trace-free sym off-diag, c1 only', 3, ((0, 1), (1, 0)), ((0, 0, 0), (0, 0, 0)), ((2, 0), (0, 2)), (1, 0)),
    ('control sigma=0 (M conformal+skew)', 1, ((2, -3), (3, 2)), ((1, 2, 3), (4, 5, 6)), ((1, 2), (3, 4)), (5, 7)),
    ('control Gamma=0', 1, ((1, 2), (4, 3)), ((0, 0, 0), (0, 0, 0)), ((0, 0), (0, 0)), (0, -3)),
]
for name, kappa, M, T, N, c in cases:
    (m11, m12), (m21, m22) = M
    sigma = (m11 - m22, m12 + m21)
    Gamma = 2 * c[1] + (m12 + m21) * kappa   # e2.(2c + (M+M^T)k) with k=(kappa,0)
    R = Ring(9, p)
    B = field(R, kappa, M, T, N, c)
    row = dict(case=name, sigma=sigma, Gamma=Gamma)
    for m in (4, 5, 6):
        row[f'm{m}'] = ext_dim(B, R, m, 2)
    print(json.dumps(row), flush=True)
