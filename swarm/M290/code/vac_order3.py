"""M290 (B), vacuum: check the closed form of the order-3 coefficient.

B = b z-hat + e1 Re grad(I_m1(|k1| r) e^{i chi1}) + e2 Re grad(I_m2(|k2| r) e^{i chi2}), chi_i = m_i th + k_i z.
Claim: in T_cyl normalisation, c21 = 8 b^6 k1^3 k2 (k1^2 - k2^2) (m1 k2 - m2 k1) rho1 rho1' rho2 cos(chi2),
       c12 = 8 b^6 k1 k2^3 (k1^2 - k2^2) (m1 k2 - m2 k1) rho1 rho2 rho2' cos(chi1),  rho_i = I_{m_i}(|k_i| r).
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *

b = arb(1)
for (m1, k1), (m2, k2) in [((3, arb(1)), (2, arb(1) / 2)), ((1, arb(2)), (-2, arb(1))), ((2, arb(-1) / 2), (1, arb(1)))]:
    for pt in [(arb('0.8'), arb('0.9'), arb('0.35')), (arb('0.5'), arb('-1.3'), arb('2.2'))]:
        P = Point(*pt)
        c = coeffs(P, uniform_z(P, b), real_vac(P, m1, k1), real_vac(P, m2, k2))
        R1 = bessel_taylor(abs(m1), -k1 ** 2, P.r0, 1)
        R2 = bessel_taylor(abs(m2), -k2 ** 2, P.r0, 1)
        rho1, rho1p, rho2, rho2p = R1[0], R1[1], R2[0], R2[1]
        chi1 = acb(m1) * P.th0 + acb(k1) * P.z0
        chi2 = acb(m2) * P.th0 + acb(k2) * P.z0
        pre = 8 * b ** 6 * (k1 ** 2 - k2 ** 2) * (m1 * k2 - m2 * k1)
        f21 = pre * k1 ** 3 * k2 * rho1 * rho1p * rho2 * chi2.cos()
        f12 = pre * k1 * k2 ** 3 * rho1 * rho2 * rho2p * chi1.cos()
        print('(%d,%s)+(%d,%s) r=%.2f | c21 = %s, |c21 - formula| <= %.1e | c12 = %s, |c12 - formula| <= %.1e' % (
            m1, k1.mid(), m2, k2.mid(), float(pt[0].mid()), s(c[2][1], 6), float(abs(c[2][1] - f21).upper()),
            s(c[1][2], 6), float(abs(c[1][2] - f12).upper())), flush=True)
