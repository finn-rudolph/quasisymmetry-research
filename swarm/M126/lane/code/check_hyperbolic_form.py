"""
Check (result.md, Section 8b, S3): in the hyperbolic variables z = a + i y = -conj(g)/(omega0 conj(K)),
omega0 = Im(conj(K) g), y = kappa^-2,  z' = omega0 z^2 - hF/omega0 + 4 i y conj(Qt),  Qt = Q conj(K)/K,
the level-3 polynomial is
    C3 / kappa^4 = A0/kappa^4 - hFF + omF * [ omega0^2 (y^2 - 3 a^2) + 2 hF + 2 omega0 a' ]
                                    - omG * [ omega0^2 (|z|^2)' - 2 omega0^3 a |z|^2 ],
where A0 is the part of C3 without hFF, omF, omG.   Also the loop identity integrand
    (Re(conj(K) g))' = |g|^2 + hF |K|^2 - 4 Re(conj(Q) K g)        (so that  -hF oint |K|^2 = oint (|K'|^2 - 4|K|^2|Q|^2)).
Random numerical data (the identities are algebraic).   Run: python3 code/check_hyperbolic_form.py
"""
import numpy as np
import level4
from level4 import compute

d = compute(2, verbose=False)
C3 = d['C3']
rng = np.random.default_rng(5)
worst = 0
for trial in range(20):
    K, g, Q, Q1, Q2 = (rng.normal() + 1j * rng.normal() for _ in range(5))
    hF = rng.normal()
    env = {'K0': K, 'Kb0': np.conj(K), 'g0': g, 'gb0': np.conj(g), 'u0': 1 / K, 'ub0': 1 / np.conj(K), 'hF': hF,
           'Q0': Q, 'Qb0': np.conj(Q), 'Q1': Q1, 'Qb1': np.conj(Q1), 'Q2': Q2, 'Qb2': np.conj(Q2), 'hFF': 0.0, 'omF': 0.0, 'omG': 0.0}
    cF = C3.coeff('omF', 1).ev(env).real
    cG = C3.coeff('omG', 1).ev(env).real
    cH = C3.coeff('hFF', 1).ev(env).real
    kap2 = abs(K) ** 2
    om0 = (np.conj(K) * g).imag
    z = -np.conj(g) / (om0 * np.conj(K)); a, y = z.real, z.imag
    Qt = Q * np.conj(K) / K
    zp = om0 * z ** 2 - hF / om0 + 4j * y * np.conj(Qt)
    ap = zp.real
    z2p = 2 * (np.conj(z) * zp).real
    predF = kap2 ** 2 * (om0 ** 2 * (y ** 2 - 3 * a ** 2) + 2 * hF + 2 * om0 * ap)
    predG = -kap2 ** 2 * (om0 ** 2 * z2p - 2 * om0 ** 3 * a * abs(z) ** 2)
    # derivative identity
    Kp = g - 2 * np.conj(K) * Q; gp = hF * K - 2 * np.conj(g) * Q
    lhs = (np.conj(Kp) * g + np.conj(K) * gp).real
    rhs = abs(g) ** 2 + hF * kap2 - 4 * (np.conj(Q) * K * g).real
    rhs2 = abs(Kp) ** 2 - 4 * kap2 * abs(Q) ** 2 + hF * kap2
    worst = max(worst, abs(y - 1 / kap2), abs(cF - predF) / (1 + abs(cF)), abs(cG - predG) / (1 + abs(cG)), abs(cH + kap2 ** 2),
                abs(lhs - rhs), abs(lhs - rhs2))
print("max discrepancy over 20 random data: %.2e" % worst)
assert worst < 1e-9
print("OK")
