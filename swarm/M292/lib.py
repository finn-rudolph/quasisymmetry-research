"""M292 shared numerics (float64 and mpmath). One-harmonic frame of the conic family.

Variable phi = omega*(l - l0). Parameters
    p = cosh(rho/2)/omega, q = sinh(rho/2)/omega, r = alpha/omega      (A = cosh rho),
    a = p + q = e^{rho/2}/omega, b = p - q = e^{-rho/2}/omega.
Frame B = (E1, E2, T) in SO(3):  B' = B hat(c),  c = (b sin phi, a cos phi, r)   (X312 harmonic.md).
SU(2) lift:  Psi' = Psi * (-i/2) c.sigma,   Psi (v.sigma) Psi^-1 = (B v).sigma.
One cell is phi -> phi + pi:  c(phi+pi) = D c(phi), D = diag(-1,-1,1), so
    B(phi+pi) = Q B(phi) D^-1,  Q = B(pi) D,      M = Psi(pi) * (-i sigma_3)  (lift of Q).
Meeting angle Theta in [0, pi]:  cos Theta = tr M / 2  (Q rotates by 2 Theta about e).
Cell displacement in phi-units: Y = int_0^pi T dphi;   pitch = Y.e.
"""
import numpy as np
from scipy.integrate import solve_ivp

S1 = np.array([[0, 1], [1, 0]], dtype=complex)
S2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
S3 = np.array([[1, 0], [0, -1]], dtype=complex)


def abr(A, w, alpha):
    rho = np.arccosh(A)
    return np.exp(rho/2)/w, np.exp(-rho/2)/w, alpha/w


def cell(a, b, r, rtol=1e-12, both=False):
    """Float64. Returns (cosTheta, pitch, e, Y, M). Integrates Psi and gamma over one cell."""
    def rhs(t, y):
        P = (y[:4] + 1j*y[4:8]).reshape(2, 2)
        cs = b*np.sin(t)*S1 + a*np.cos(t)*S2 + r*S3
        dP = P @ (-0.5j*cs)
        # T = B e3 : Psi sigma3 Psi^dagger = T.sigma
        Tm = P @ S3 @ P.conj().T
        T = np.array([Tm[0, 1].real, -Tm[0, 1].imag, Tm[0, 0].real])
        d = dP.ravel()
        return np.concatenate([d.real, d.imag, T])
    y0 = np.concatenate([np.eye(2).ravel(), np.zeros(4), np.zeros(3)])
    sol = solve_ivp(rhs, (0, np.pi), y0, method='DOP853', rtol=rtol, atol=1e-14)
    y = sol.y[:, -1]
    P = (y[:4] + 1j*y[4:8]).reshape(2, 2)
    Y = y[8:11]
    M = P @ (-1j*S3)
    c = M.trace().real/2
    # M = cos Theta - i sin Theta e.sigma
    X = (M - c*np.eye(2))*1j          # = sin Theta e.sigma
    v = np.array([X[0, 1].real, -X[0, 1].imag, X[0, 0].real])
    s = np.linalg.norm(v)
    e = v/s if s > 0 else v
    return c, float(Y @ e), e, Y, M


def theta_pitch(a, b, r, rtol=1e-12):
    c, z, e, Y, M = cell(a, b, r, rtol)
    return float(np.arccos(np.clip(c, -1, 1))), z
