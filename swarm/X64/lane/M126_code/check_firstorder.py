"""
Numerical checks of the first-order (level-2) formulas of result.md, Section 3.

(A) Exact helical field chi = z + eps I_1(k r) sin(phi - k z) (Killing u): the flux-surface elongation e computed
    from the Hessian of psi on the normal plane satisfies  tau = Omega cosh d,  cosh d = (e + 1/e)/2,
    Omega = sqrt(-h_F) (in units |B| = 1 on the axis), and  Delta psi = -2 Omega cosh d * sign.
(B) Synthetic non-Killing level-2 data: integrate K' = g - 2 Kb Q, g' = hF K - 2 gb Q for a random smooth Q(s);
    check: omega0 = Im(Kb g) constant; with a = -Re(Kb g)/(omega0 kappa^2), z = a + i kappa^-2:
      Riccati  a' = -2 tau/kappa^2 + omega0 (kappa^-4 + a^2) - hF/omega0,
      Qtilde = Q Kb^2/kappa^2 = (i/4y)(zbar' - omega0 zbar^2 + hF/omega0),
      S_nm = kappa^2 a'/2 = Omega cosh d(ztilde, i) - tau,  ztilde = (omega0/Omega) z.
Run: python3 code/check_firstorder.py
"""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

# ---------------------------------------------------------------- (A)
eps, k = 0.6, 1.0
I1 = lambda x: iv(1, x)
I1p = lambda x: iv(0, x) - iv(1, x) / x
r0 = brentq(lambda r: eps * I1(k * r) * (1 + k * k * r * r) - k * r * r, 1e-6, 0.5)
c = np.sqrt(1 + k * k * r0 * r0)
kappa, tau = r0 * k * k / c ** 2, k / c ** 2

def Bvec(x):
    r = np.hypot(x[0], x[1]); phi = np.arctan2(x[1], x[0]); xi = phi - k * x[2]
    Br = eps * k * I1p(k * r) * np.sin(xi); Bp = eps / r * I1(k * r) * np.cos(xi); Bz = 1 - eps * k * I1(k * r) * np.cos(xi)
    er = np.array([np.cos(phi), np.sin(phi), 0]); ep = np.array([-np.sin(phi), np.cos(phi), 0])
    return Br * er + Bp * ep + Bz * np.array([0, 0, 1.0])

def u0(x):
    return np.array([-k * x[1], k * x[0], 1.0])       # d_z + k d_phi

g0 = np.array([r0, 0, 0.0]); b = np.linalg.norm(Bvec(g0))
T = np.array([0, k * r0, 1.0]) / c; n = np.array([-1.0, 0, 0]); m = np.cross(T, n)
V = lambda x: np.cross(Bvec(x), u0(x))                  # grad psi (for chi/b and u = b u0)
h = 1e-4
A = np.zeros((2, 2))
for j, w in enumerate((n, m)):
    dV = (V(g0 + h * w) - V(g0 - h * w)) / (2 * h)
    A[0, j], A[1, j] = dV @ n, dV @ m
lam = np.linalg.eigvalsh((A + A.T) / 2)
e = np.sqrt(max(abs(lam)) / min(abs(lam)))
# Omega from field-line dynamics: F along a nearby field line oscillates with frequency Omega (unit |B|=1): use hF from the engine test
# here: Omega^2 = -hF with hF = (i tau g + 2 gb Q)/K in units b = 1; Q from chi_2:
def chi(x):
    r = np.hypot(x[0], x[1]); phi = np.arctan2(x[1], x[0])
    return (x[2] + eps * I1(k * r) * np.sin(phi - k * x[2])) / b
d2 = lambda v, w: (chi(g0 + h * 10 * (v + w)) - chi(g0 + h * 10 * (v - w)) - chi(g0 - h * 10 * (v - w)) + chi(g0 - h * 10 * (v + w))) / (4 * (10 * h) ** 2)
Hnn, Hnm = d2(n, n), d2(n, m)
Q = 0.5 * (Hnn + 1j * Hnm)
g = 1j * tau * kappa + 2 * kappa * Q
hF = ((1j * tau * g + 2 * np.conj(g) * Q) / kappa).real
Om = np.sqrt(-hF)
print("(A) helical: tau = %.6f, Omega = %.6f, elongation e = %.6f" % (tau, Om, e))
print("    tau/Omega = %.6f   vs   cosh d = (e+1/e)/2 = %.6f" % (tau / Om, (e + 1 / e) / 2))
print("    trace of normal Hessian of psi = %.6f  vs  -(2 tau + kappa^2 a') = -2 tau = %.6f   (definite: %s)" % (
    lam.sum(), -2 * tau, lam[0] * lam[1] > 0))
print("    det of normal Hessian = %.6f  vs  -hF = Omega^2 = %.6f" % (lam[0] * lam[1], Om ** 2))
assert abs(tau / Om - (e + 1 / e) / 2) < 1e-5 and abs(lam.sum() + 2 * tau) < 1e-5 and abs(lam[0] * lam[1] - Om ** 2) < 1e-5

# ---------------------------------------------------------------- (B)
hF = -0.8
Qf = lambda s: (0.10 + 0.05 * np.sin(1.3 * s)) + 1j * (0.2 + 0.07 * np.cos(0.7 * s + 0.4))
Qp = lambda s: (0.05 * 1.3 * np.cos(1.3 * s)) + 1j * (-0.07 * 0.7 * np.sin(0.7 * s + 0.4))

def rhs(s, y):
    K, g = y[0] + 1j * y[1], y[2] + 1j * y[3]
    Kp = g - 2 * np.conj(K) * Qf(s); gp = hF * K - 2 * np.conj(g) * Qf(s)
    return [Kp.real, Kp.imag, gp.real, gp.imag]
sol = solve_ivp(rhs, [0, 6], [1.0, 0.0, 0.2, 1.4], rtol=1e-12, atol=1e-13, dense_output=True)

def data(s):
    y = sol.sol(s); K, g = y[0] + 1j * y[1], y[2] + 1j * y[3]
    Kp = g - 2 * np.conj(K) * Qf(s); gp = hF * K - 2 * np.conj(g) * Qf(s)
    kap = abs(K); tau = (np.conj(K) * Kp).imag / kap ** 2
    om0 = (np.conj(K) * g).imag
    z = -np.conj(g) / (om0 * np.conj(K))                   # z = a + i kappa^-2
    zp = -(np.conj(gp) * np.conj(K) - np.conj(g) * np.conj(Kp)) / (om0 * np.conj(K) ** 2)   # exact derivative via the ODE
    return K, g, kap, tau, om0, z, zp
err = 0
om_ref = data(0.5)[4]
for s in np.linspace(0.5, 5.5, 11):
    K, g, kap, tau, om0, z, zp = data(s)
    a, y, ap = z.real, z.imag, zp.real
    assert abs(y - kap ** -2) < 1e-9
    ric = -2 * tau * y + om0 * (y * y + a * a) - hF / om0
    Qt = Qf(s) * np.conj(K) ** 2 / kap ** 2
    Qt2 = 1j / (4 * y) * (np.conj(zp) - om0 * np.conj(z) ** 2 + hF / om0)
    Om = np.sign(om0) * np.sqrt(-hF); zt = om0 / Om * z
    coshd = (1 + abs(zt) ** 2) / (2 * zt.imag)
    err = max(err, abs(ap - ric), abs(Qt - Qt2), abs(0.5 * kap ** 2 * ap - (Om * coshd - tau)), abs(om0 - om_ref))
print("(B) synthetic level-2 data: max error in [omega0 const, Riccati, Qtilde formula, S_nm formula] = %.2e" % err)
assert err < 1e-6
print("CHECKS PASSED")
