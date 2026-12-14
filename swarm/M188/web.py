"""Paraboloidal members of the exact vacuum family of refs/vacuum_nested_surfaces.tex (Appendix "Explicit fields").

Coordinates (u, v, zeta), position map (em_pmap), metric (em_metric):
    dX^2 = P^2 (du^2 + dv^2) + 2 P E du dv + D dzeta^2,  P = cosh u cosh v,  E = sinh u sinh v - sin 2 zeta,
    D = P^2 - E^2.
Potential derivatives: Phi_u = b = Im sn(z1|m), Phi_v = e = Im sn(z2|m), Phi_zeta = A = Re[sn(z1|m) + sn(z2|m)],
    z1 = K + kappa (u - u0) + i tau,  z2 = K + kappa (v - v0) + i (K' + tau),  tau = kappa zeta + delta,
    kappa = 2 N K' / pi.
Contravariant field: B^u = (b - h e)/D, B^v = (e - h b)/D, B^zeta = A/D, h = E/P.
|B|^2 = (b^2 + e^2 - 2 h b e + A^2)/D.
Label (prl_label): psi^2 = dn_f^2 (U - V)^2 / ((cn_f^2 + m U^2 sn_f^2)(cn_f^2 + m V^2 sn_f^2)),
    U = cd(x|m), V = 1/(k cd(y|m)), (sn_f, cn_f, dn_f) at tau with parameter 1 - m.
"""
import numpy as np
from scipy.special import ellipj, ellipk
from scipy.optimize import brentq


def jac_complex(x, y, m):
    """sn, cn, dn of x + i y with parameter m (x, y real arrays)."""
    s, c, d, _ = ellipj(x, m)
    s1, c1, d1, _ = ellipj(y, 1.0 - m)
    den = c1 * c1 + m * s * s * s1 * s1
    sn = (s * d1 + 1j * c * d * s1 * c1) / den
    cn = (c * c1 - 1j * s * d * s1 * d1) / den
    dn = (d * c1 * d1 - 1j * m * s * c * s1) / den
    return sn, cn, dn


class Parab:
    L = 2.0 * np.pi  # period of zeta

    def __init__(self, ratio, u0, v0=0.0, delta=0.0, N=1, m=None):
        """ratio = K'/K (or give the parameter m directly)."""
        if m is None:
            m = brentq(lambda mm: ellipk(1.0 - mm) / ellipk(mm) - ratio, 1e-13, 1.0 - 1e-13, xtol=1e-16)
        self.m = m
        self.k = np.sqrt(self.m)
        self.K = ellipk(self.m)
        self.Kp = ellipk(1.0 - self.m)
        self.N = N
        self.kappa = 4.0 * N * self.Kp / self.L
        self.u0, self.v0, self.delta = u0, v0, delta
        self.iota_formula = 1.0 / (np.cosh(np.pi * self.K / self.Kp) * np.cosh(u0))  # stated for v0 = delta = 0, N = 1
        self.dPhi_turn = 4.0 * np.pi * N / (self.kappa * self.k)

    def profiles(self, u, v, zeta):
        x = self.kappa * (u - self.u0)
        y = self.kappa * (v - self.v0)
        tau = np.mod(self.kappa * zeta + self.delta, 4.0 * self.Kp)
        sn1, _, _ = jac_complex(self.K + x, tau, self.m)
        sn2, _, _ = jac_complex(self.K + y, np.mod(self.Kp + tau, 4.0 * self.Kp), self.m)
        return sn1.imag, sn2.imag, (sn1 + sn2).real

    def geom(self, u, v, zeta):
        P = np.cosh(u) * np.cosh(v)
        E = np.sinh(u) * np.sinh(v) - np.sin(2.0 * zeta)
        return P, E, P * P - E * E

    def F(self, u, v, zeta):
        b, e, A = self.profiles(u, v, zeta)
        P, E, D = self.geom(u, v, zeta)
        h = E / P
        return (b * b + e * e - 2.0 * h * b * e + A * A) / D

    def contra(self, u, v, zeta):
        """B^u, B^v, B^zeta and |B|^2."""
        b, e, A = self.profiles(u, v, zeta)
        P, E, D = self.geom(u, v, zeta)
        h = E / P
        return (b - h * e) / D, (e - h * b) / D, A / D, (b * b + e * e - 2.0 * h * b * e + A * A) / D

    def G(self, u, v, zeta, hfd=2e-4):
        """G = B.grad F by fourth-order central differences of F."""
        Bu, Bv, Bz, _ = self.contra(u, v, zeta)

        def d(fun, i):
            def sh(s):
                a = [u, v, zeta]
                a[i] = a[i] + s
                return fun(*a)
            return (8.0 * (sh(hfd) - sh(-hfd)) - (sh(2 * hfd) - sh(-2 * hfd))) / (12.0 * hfd)
        return Bu * d(self.F, 0) + Bv * d(self.F, 1) + Bz * d(self.F, 2)

    def psi(self, u, v, zeta):
        x = self.kappa * (u - self.u0)
        y = self.kappa * (v - self.v0)
        tau = np.mod(self.kappa * zeta + self.delta, 4.0 * self.Kp)
        s, c, d, _ = ellipj(x, self.m)
        U = c / d
        s2, c2, d2, _ = ellipj(y, self.m)
        V = d2 / (self.k * c2)
        sf, cf, df, _ = ellipj(tau, 1.0 - self.m)
        return np.sqrt(df * df * (U - V) ** 2 / ((cf * cf + self.m * U * U * sf * sf) * (cf * cf + self.m * V * V * sf * sf)))

    def X(self, u, v, zeta):
        return np.array([np.sinh(u) * np.cos(zeta) - np.sinh(v) * np.sin(zeta),
                         np.sinh(u) * np.sin(zeta) - np.sinh(v) * np.cos(zeta),
                         np.sinh(u) * np.sinh(v) + 0.5 * np.sin(2.0 * zeta)])

    def rhs(self, zeta, yv, gfuns=()):
        """d/dzeta of (u, v, Phi, int g_i(F) dPhi ...)."""
        u, v = yv[0], yv[1]
        b, e, A = self.profiles(u, v, zeta)
        P, E, D = self.geom(u, v, zeta)
        h = E / P
        num = b * b + e * e - 2.0 * h * b * e + A * A
        F = num / D
        dPhi = num / A
        out = [(b - h * e) / A, (e - h * b) / A, dPhi]
        for g in gfuns:
            out.append(g(F) * dPhi)
        return out


class Ellip(Parab):
    """Ellipsoidal geometry (em_emap): R = (u+v)/4, S = (u-v)/4, tau_g = zeta/2 + K(1-m_g)/2, L = 8 K(1-m_g),
    lambda = sn^-2(R|m_g), nu = m_g sn^2(S|m_g), mu = 1 - (1-m_g) sn^2(tau_g|1-m_g), P = (lambda-nu)/4,
    E = (lambda+nu-2mu)/4."""

    def __init__(self, mg, m, u0, v0, delta=0.0, N=1):
        self.mg = mg
        self.Kg = ellipk(mg)
        self.Kt = ellipk(1.0 - mg)
        self.L = 8.0 * self.Kt
        super().__init__(None, u0, v0, delta, N, m=m)
        self.iota_formula = np.nan

    def _lmn(self, u, v, zeta):
        sR, cR, dR, _ = ellipj((u + v) / 4.0, self.mg)
        sS, cS, dS, _ = ellipj((u - v) / 4.0, self.mg)
        st, ct, dt, _ = ellipj(np.mod(zeta / 2.0 + self.Kt / 2.0, 4.0 * self.Kt), 1.0 - self.mg)
        return (sR, cR, dR), (sS, cS, dS), (st, ct, dt)

    def geom(self, u, v, zeta):
        (sR, cR, dR), (sS, cS, dS), (st, ct, dt) = self._lmn(u, v, zeta)
        lam = 1.0 / (sR * sR)
        nu = self.mg * sS * sS
        mu = 1.0 - (1.0 - self.mg) * st * st
        P = (lam - nu) / 4.0
        E = (lam + nu - 2.0 * mu) / 4.0
        return P, E, P * P - E * E

    def X(self, u, v, zeta):
        (sR, cR, dR), (sS, cS, dS), (st, ct, dt) = self._lmn(u, v, zeta)
        return np.array([cR * st * dS, dR * ct * cS, dt * sS]) / sR
