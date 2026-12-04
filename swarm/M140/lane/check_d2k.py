"""Check: at any real point, D^2 k / k = D l + l^2 with l = D log k = a + b - 2(c + d), and
D l = 2hF - a^2 - b^2 - 4(b - a)(c - d) - 4(c - d)^2 - 2(c u + d v)  (from (L2) and Dc = c(b - a + 2c - 2d + u))."""
import numpy as np
import zj, series_engine as se
rng = np.random.default_rng(5)
z = zj.random_starts(rng, 5)
x0, consts = zj.to_state(z)
out = se.phi_series(x0, consts, J=1, extra_k=3)
K, Kb, g, gb, Q, Qb, Q1, Qb1, J = x0.T
hF = consts[:, 0]
a, b = g / K, gb / Kb
c, d = Kb * Q / K, K * Qb / Kb
u, v = Q1 / Q, Qb1 / Qb
l = a + b - 2 * (c + d)
Dl = 2 * hF - a**2 - b**2 - 4 * (b - a) * (c - d) - 4 * (c - d)**2 - 2 * (c * u + d * v)
k = out['k']
print('Dk/k - l', np.abs(k[:, 1] / k[:, 0] - l).max())
print('D2k/k - (Dl + l^2)', np.abs(2 * k[:, 2] / k[:, 0] - (Dl + l**2)).max(), np.abs(Dl).max())
