"""M290 (B2): vacuum order-4 closed forms in the two cases where order 3 vanishes (B = b z-hat + grad phi,
phi = e1 phi_1 + e2 phi_2, phi_i = rho_i(r) cos chi_i, chi_i = m_i th + k_i z).  T_cyl convention.

(A) k_1 = 0 (phi_1 = r^|m1| cos m1 th), k_2 != 0: c31 = c22 = 0 and
    c13 = 16 b^5 m1 k2^6 rho2 rho2' r^(|m1|-1) [ |m1| rho2' sin chi1 cos chi2 - (m1 m2 rho2 / r) cos chi1 sin chi2 ].
(B) |k_1| = |k_2| = k: the order-4 part of T is  -4 b^5 k^2 det d(phi_z, phi, Psi)/d(r,th,z),
    Psi = 4 |grad phi_z|^2 - 5 k^2 |grad phi|^2.
Both are compared with the exact order-4 coefficients c31, c22, c13 of T (code/b_modes.py coeffs, 2-D DFT).
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *


def phi_jet(P, m, k, conj=False):
    n = P.order + 2
    if k != 0:
        R = radial(bessel_taylor(m, -arb(k) ** 2, P.r0, n), n)
    else:
        R = radial(power_taylor(abs(m), P.r0, n), n)
    E = angular(-m if conj else m, -k if conj else k, P.th0, P.z0, n)
    return R * E


def real_phi(P, m, k):
    return (phi_jet(P, m, k) + phi_jet(P, m, k, True)) * acb(0.5)


def grad2(f, P):
    return f.d(0) * f.d(0) + (P.rinv * f.d(1)) * (P.rinv * f.d(1)) + f.d(2) * f.d(2)


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def formula_B(P, f1, f2, k, b):
    """Coefficients a_n of t^n in -4 b^5 k^2 det d(phi_z, phi, Psi) for phi = f1 + t f2 (homogeneous degree 4)."""
    vals = []
    for j in range(N):
        phi = f1 + f2 * OMEGA[j]
        pz = phi.d(2)
        Psi = grad2(pz, P) * 4 - grad2(phi, P) * (5 * k ** 2)
        vals.append(det3([pz.grad(), phi.grad(), Psi.grad()]) * (-4 * b ** 5 * k ** 2))
    return [sum((vals[j] * OMEGA[(-n * j) % N] for j in range(N)), acb(0)) / N for n in range(N)]


def formula_A(P, m1, m2, k2, b):
    rho = bessel_taylor(m2, -arb(k2) ** 2, P.r0, 1)
    r2, r2p = rho[0], rho[1]
    r = acb(P.r0)
    ch1 = acb(m1) * acb(P.th0)
    ch2 = acb(m2) * acb(P.th0) + acb(k2) * acb(P.z0)
    return (16 * b ** 5 * m1 * acb(k2) ** 6 * r2 * r2p * r ** (abs(m1) - 1)
            * (abs(m1) * r2p * ch1.sin() * ch2.cos() - acb(m1 * m2) * r2 / r * ch1.cos() * ch2.sin()))


half = arb(1) / 2
pts = [(arb('0.8'), arb('0.9'), arb('0.35')), (arb('0.55'), arb('2.1'), arb('-0.7'))]
print('== (A) k1 = 0')
for (m1, m2, k2), b in [((1, 1, half), 1), ((2, 1, arb(1)), 1), ((3, -1, arb(2)), 1), ((-2, 2, half), 1),
                        ((1, 0, arb(1)), 1), ((2, 1, arb(1)), arb('1.5'))]:
    for pt in pts:
        P = Point(*pt)
        c = coeffs(P, uniform_z(P, b), real_vac(P, m1, 0), real_vac(P, m2, k2))
        fA = formula_A(P, m1, m2, k2, b)
        print('  (%d,0)+(%d,%s) b=%s r=%.2f | c13 %s formula %s |diff| <= %.1e | c31, c22 <= %.1e' % (
            m1, m2, k2.str(3, radius=False), arb(b).str(3, radius=False), float(pt[0].mid()), s(c[1][3], 6), s(fA, 6),
            float(abs(c[1][3] - fA).upper()), max(float(abs(c[3][1]).upper()), float(abs(c[2][2]).upper()))), flush=True)
print('== (B) |k1| = |k2|')
for (m1, k1, m2, k2), b in [((1, arb(1), 2, arb(1)), 1), ((1, half, -1, half), 1), ((1, arb(1), 1, arb(-1)), 1),
                            ((2, half, 3, -half), 1), ((0, arb(1), 2, arb(1)), 1), ((3, arb(2), 1, arb(-2)), 1),
                            ((1, half, -1, half), arb('1.5'))]:
    k = abs(k1)
    for pt in pts:
        P = Point(*pt)
        c = coeffs(P, uniform_z(P, b), real_vac(P, m1, k1), real_vac(P, m2, k2))
        a = formula_B(P, real_phi(P, m1, k1), real_phi(P, m2, k2), k, b)
        diffs = [abs(c[3][1] - a[1]).upper(), abs(c[2][2] - a[2]).upper(), abs(c[1][3] - a[3]).upper()]
        print('  (%d,%s)+(%d,%s) b=%s r=%.2f | c31 c22 c13 = %s, %s, %s | max |diff| %.1e | c21 c12 <= %.1e' % (
            m1, k1.str(3, radius=False), m2, k2.str(3, radius=False), arb(b).str(3, radius=False), float(pt[0].mid()),
            s(c[3][1], 4), s(c[2][2], 4), s(c[1][3], 4), float(max(diffs)),
            max(float(abs(c[2][1]).upper()), float(abs(c[1][2]).upper()))), flush=True)
