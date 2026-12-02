"""
Check of the second-order total torsion of a closed curve near a circle (result.md, Section 7f, Proposition 7.8(d) and
Theorem 9): for  r(phi) = (1 + e xi(phi)) e_R(phi) + e zeta(phi) e_z,
    oint tau ds = e^2 * oint kappa_1 zeta' dphi + O(e^3),      kappa_1 = -(xi'' + xi),   tau_1 = zeta''' + zeta',
and for a single mode n:  oint kappa_1 zeta' dphi = -(1/(n^2-1)) oint kappa_1 tau_1 dphi.
(Gauss-Bonnet for the tangent indicatrix: oint tau ds = oint T_z d(longitude of T).)   Floating point.
Run: python3 code/total_torsion_check.py
"""
import numpy as np

N = 4096
phi = np.arange(N) * 2 * np.pi / N
k = np.fft.fftfreq(N, d=1.0 / N)


def d(f, j=1):
    return np.real(np.fft.ifft((1j * k) ** j * np.fft.fft(f)))


def total_torsion(xi, zeta, e):
    R = 1 + e * xi
    r = np.stack([R * np.cos(phi), R * np.sin(phi), e * zeta])
    r1 = np.stack([d(c) for c in r]); r2 = np.stack([d(c, 2) for c in r]); r3 = np.stack([d(c, 3) for c in r])
    cr = np.cross(r1.T, r2.T)
    tau = np.einsum('ij,ij->i', cr, r3.T) / np.einsum('ij,ij->i', cr, cr)
    return np.sum(tau * np.linalg.norm(r1, axis=0)) * 2 * np.pi / N


worst = 0
for (modes_x, modes_z) in (({3: (0.7, 0.2)}, {3: (0.5, 1.1)}), ({2: (0.4, 0.0), 5: (0.3, 0.9)}, {2: (0.6, 0.7), 5: (-0.2, 0.3)}), ({4: (1.0, 0.0)}, {4: (1.0, 1.3)})):
    xi = sum(a * np.cos(n * phi + p) for n, (a, p) in modes_x.items())
    zeta = sum(a * np.cos(n * phi + p) for n, (a, p) in modes_z.items())
    kap1 = -(d(xi, 2) + xi)
    tau1 = d(zeta, 3) + d(zeta)
    pred = np.sum(kap1 * d(zeta)) * 2 * np.pi / N
    X2 = np.sum(kap1 * tau1) * 2 * np.pi / N
    line = []
    for e in (1e-2, 3e-3, 1e-3):
        th = total_torsion(xi, zeta, e) / e ** 2
        line.append("%.6f" % th)
        last = th
    worst = max(worst, abs(last - pred) / (abs(pred) + 1e-12))
    extra = ""
    if len(modes_x) == 1:
        n = list(modes_x)[0]
        extra = ";  -(1/(n^2-1)) oint kappa1 tau1 = %.6f" % (-X2 / (n * n - 1))
    print("modes %s: oint tau ds / e^2 = %s  ->  oint kappa1 zeta' = %.6f%s" % (sorted(modes_x), ", ".join(line), pred, extra))
assert worst < 5e-3
print("OK")
