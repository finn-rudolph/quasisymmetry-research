"""Numerical check of Proposition 5 of proof.md: return map of Phi = phi + eta Phi_1 to second order.

Phi_1 = sum of terms  coef * I_m(k R) * cos(k z + beta) * {cos(m phi) | sin(m phi)}   (each term harmonic).
Predicted: P - id = 2 pi eta^2 R (d_z psi2, -d_R psi2) + O(eta^3), psi2 = (R^3/2) sum_m (1/m) {b_m, a_m},
{a, b} = a_R b_z - a_z b_R, a_m (b_m) the cos (sin) coefficient.

Case 1: a generic Phi_1: compares P - id with the prediction.
Case 2: Phi_1 = c1 sin(phi) + c2 cos(2 phi), no mirror, psi2 = 0: checks |P - id| = O(eta^3).
Case 3: Phi_1 odd in phi (mirror): P = id exactly.
Float64, DOP853 rtol 1e-13.
"""
import sys
import numpy as np
from scipy.special import iv, ivp
from scipy.integrate import solve_ivp


class Field:
    def __init__(self, terms):
        self.terms = terms  # (coef, m, k, beta, 'c'|'s')

    def grad(self, R, phi, z):
        """dPhi1/dR, dPhi1/dphi, dPhi1/dz."""
        gR = gp = gz = 0.0
        for c, m, k, be, kind in self.terms:
            I, Ip = iv(m, k * R), k * ivp(m, k * R)
            cz, sz = np.cos(k * z + be), np.sin(k * z + be)
            if kind == 'c':
                f, fp = np.cos(m * phi), -m * np.sin(m * phi)
            else:
                f, fp = np.sin(m * phi), m * np.cos(m * phi)
            gR += c * Ip * cz * f
            gp += c * I * cz * fp
            gz += -c * k * I * sz * f
        return gR, gp, gz

    def coef(self, R, z, m, kind):
        """coefficient function a_m (kind 'c') or b_m ('s') and its R, z derivatives."""
        a = aR = az = 0.0
        for c, mm, k, be, kd in self.terms:
            if mm == m and kd == kind:
                a += c * iv(m, k * R) * np.cos(k * z + be)
                aR += c * k * ivp(m, k * R) * np.cos(k * z + be)
                az += -c * k * iv(m, k * R) * np.sin(k * z + be)
        return a, aR, az

    def psi2(self, R, z):
        s = 0.0
        for m in sorted({t[1] for t in self.terms}):
            _, aR, az = self.coef(R, z, m, 'c')
            _, bR, bz = self.coef(R, z, m, 's')
            s += (bR * az - bz * aR) / m
        return 0.5 * R ** 3 * s

    def drift2(self, R, z, h=1e-4):
        d = lambda f, x: (8 * (f(x + h) - f(x - h)) - (f(x + 2 * h) - f(x - 2 * h))) / (12 * h)
        pz = d(lambda zz: self.psi2(R, zz), z)
        pR = d(lambda RR: self.psi2(RR, z), R)
        return 2 * np.pi * R * np.array([pz, -pR])

    def ret(self, R, z, eta):
        def rhs(phi, y):
            gR, gp, gz = self.grad(y[0], phi, y[1])
            den = 1.0 + eta * gp
            return [eta * y[0] ** 2 * gR / den, eta * y[0] ** 2 * gz / den]
        sol = solve_ivp(rhs, [0.0, 2 * np.pi], [R, z], method='DOP853', rtol=1e-13, atol=1e-15)
        return sol.y[:, -1] - np.array([R, z])


pts = [(1.0, 0.0), (0.9, 0.15), (1.1, -0.2), (1.05, 0.3)]

print("== case 1: generic Phi_1")
g = Field([(1.0, 1, 1.0, 0.0, 'c'), (1.0, 1, 1.0, -np.pi / 2, 's'), (0.7, 2, 1.5, 0.4, 'c'), (0.5, 2, 1.5, -1.0, 's'),
           (0.3, 1, 2.0, 0.7, 's')])
for eta in (0.02, 0.01, 0.005):
    worst = 0.0
    for R, z in pts:
        d = g.ret(R, z, eta)
        pred = eta ** 2 * g.drift2(R, z)
        worst = max(worst, np.linalg.norm(d - pred) / np.linalg.norm(pred))
    print(f"   eta={eta}: max |P - id - prediction| / |prediction| = {worst:.3e}   (expected O(eta))")
R, z = pts[1]
print(f"   at (R,z)=({R},{z}), eta=0.005: P - id = {g.ret(R, z, 0.005)},  prediction = {0.005**2 * g.drift2(R, z)}")

print("== case 2: Phi_1 = c1 sin(phi) + c2 cos(2 phi), c1 = I1(R)cos z + 0.5 I1(2R)cos(2z+0.9), c2 = 0.6 I2(1.5R)cos(1.5z+0.3)")
f2 = Field([(1.0, 1, 1.0, 0.0, 's'), (0.5, 1, 2.0, 0.9, 's'), (0.6, 2, 1.5, 0.3, 'c')])
print(f"   psi2 at the test points: {[f2.psi2(R, z) for R, z in pts]}")
prev = None
for eta in (0.04, 0.02, 0.01, 0.005):
    dn = max(np.linalg.norm(f2.ret(R, z, eta)) for R, z in pts)
    print(f"   eta={eta}: max |P - id| = {dn:.4e}, /eta^3 = {dn / eta ** 3:.5f}" + ("" if prev is None else f", ratio to previous = {prev / dn:.3f} (8 for eta^3)"))
    prev = dn
print("   third-order coefficient (P - id)/eta^3 at the test points, eta=0.005:")
for R, z in pts:
    print(f"     ({R},{z}): {f2.ret(R, z, 0.005) / 0.005 ** 3}")

print("== case 3: mirror class, Phi_1 = c1 sin(phi) + c2 sin(2 phi)")
f3 = Field([(1.0, 1, 1.0, 0.0, 's'), (0.5, 1, 2.0, 0.9, 's'), (0.6, 2, 1.5, 0.3, 's')])
print(f"   eta=0.02: max |P - id| = {max(np.linalg.norm(f3.ret(R, z, 0.02)) for R, z in pts):.2e}")
sys.exit(0)
