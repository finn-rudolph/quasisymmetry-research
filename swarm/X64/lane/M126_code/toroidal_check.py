"""
Validation (floating point, not part of a proof) of the formulas used in Theorem 8 (result.md, Section 7e).

Cartesian test with finite differences:
 (1) Lemma 7.5: u = d_phi + b(R) d_z satisfies div u = 0, [u, grad phi] = 0, u . grad phi = 1.
 (2) For chi = phi + eps*chi1:  F = R^-2 + eps*2 R^-2 d_phi chi1 + O(eps^2),
     G = B(F) = -2 eps R^-3 (d_R chi1 - R^-1 d_phi^2 chi1) + O(eps^2).
 (3) The four functions cos(phi)/R, sin(phi)/R, z cos(phi)/R, z sin(phi)/R are V(phi) for the Killing fields
     d_y, -d_x, -(y d_z - z d_y), -(z d_x - x d_z); they are harmonic and have eta = d_R chi + chi/R = 0.
 (4) For a first-order deformation by a rigid motion, chi1 = V phi, u1 = [V, u0] solves the linearised items 1-2.
Run: python3 code/toroidal_check.py
"""
import numpy as np

h = 1e-3


def grad(f, x):
    g = np.zeros(3)
    for i in range(3):
        e = np.zeros(3); e[i] = h
        g[i] = (f(x + e) - f(x - e)) / (2 * h)
    return g


def jac(v, x):
    J = np.zeros((3, 3))
    for i in range(3):
        e = np.zeros(3); e[i] = h
        J[:, i] = (v(x + e) - v(x - e)) / (2 * h)
    return J


def bracket(u, v, x):
    return jac(v, x) @ u(x) - jac(u, x) @ v(x)


def cyl(x):
    return np.hypot(x[0], x[1]), np.arctan2(x[1], x[0]), x[2]


phi = lambda x: np.arctan2(x[1], x[0])
gphi = lambda x: np.array([-x[1], x[0], 0.0]) / (x[0] ** 2 + x[1] ** 2)
b = lambda R: 0.7 * (R - 1.0) + 0.4 * (R - 1.0) ** 2            # b(R0) = 0 at R0 = 1
u0 = lambda x: np.array([-x[1], x[0], b(np.hypot(x[0], x[1]))])
pts = [np.array([1.1, 0.2, 0.15]), np.array([0.8, -0.3, -0.1]), np.array([0.2, 1.05, 0.05])]

# (1)
err = 0
for x in pts:
    err = max(err, abs(np.trace(jac(u0, x))), np.max(np.abs(bracket(u0, gphi, x))), abs(u0(x) @ gphi(x) - 1))
print("(1) Lemma 7.5: max error %.1e" % err)
assert err < 1e-5

# (2)
chi1 = lambda x: np.sin(1.3 * x[0]) * np.cosh(0.7 * x[1]) * np.exp(0.5 * x[2]) + 0.3 * x[0] * x[1] * x[2]   # any function
eps = 1e-4


def FG(x, e):
    B = lambda y: gphi(y) + e * grad(chi1, y)
    F = lambda y: B(y) @ B(y)
    return F(x), B(x) @ grad(F, x)


def cyl_derivs(f, x):
    R, p, z = cyl(x)
    g = lambda R_, p_, z_: f(np.array([R_ * np.cos(p_), R_ * np.sin(p_), z_]))
    dR = (g(R + h, p, z) - g(R - h, p, z)) / (2 * h)
    dp = (g(R, p + h, z) - g(R, p - h, z)) / (2 * h)
    dpp = (g(R, p + h, z) - 2 * g(R, p, z) + g(R, p - h, z)) / h ** 2
    return R, dR, dp, dpp


err = 0
for x in pts:
    Fp, Gp = FG(x, eps); Fm, Gm = FG(x, -eps)
    F1, G1 = (Fp - Fm) / (2 * eps), (Gp - Gm) / (2 * eps)
    R, dR, dp, dpp = cyl_derivs(chi1, x)
    err = max(err, abs(F1 - 2 * dp / R ** 2), abs(G1 + 2 * (dR - dpp / R) / R ** 3))
print("(2) first-order F and G: max error %.1e" % err)
assert err < 1e-4

# (3), (4)
Vs = [(lambda x: np.array([0.0, 1.0, 0.0]), lambda x: np.cos(phi(x)) / np.hypot(x[0], x[1])),
      (lambda x: np.array([-1.0, 0.0, 0.0]), lambda x: np.sin(phi(x)) / np.hypot(x[0], x[1])),
      (lambda x: -np.array([0.0, -x[2], x[1]]), lambda x: x[2] * np.cos(phi(x)) / np.hypot(x[0], x[1])),
      (lambda x: -np.array([x[2], 0.0, -x[0]]), lambda x: x[2] * np.sin(phi(x)) / np.hypot(x[0], x[1]))]
err3 = err4 = 0
for V, c1 in Vs:
    for x in pts:
        err3 = max(err3, abs(V(x) @ gphi(x) - c1(x)))
        lap = sum((c1(x + e) - 2 * c1(x) + c1(x - e)) / h ** 2 for e in (np.eye(3) * h))
        R, dR, dp, dpp = cyl_derivs(c1, x)
        err3 = max(err3, abs(lap), abs(dR + c1(x) / R))
        # linearised items 1-2 with chi1 = V phi, u1 = -[V, u0]
        u1 = lambda y, V=V: bracket(V, u0, y)
        g1 = lambda y, c1=c1: grad(c1, y)
        err4 = max(err4, abs(u0(x) @ g1(x) + u1(x) @ gphi(x)), abs(np.trace(jac(u1, x))),
                   np.max(np.abs(bracket(u0, g1, x) + bracket(u1, gphi, x))))
print("(3) the four n = +-1 modes are V(phi), harmonic, eta = 0: max error %.1e" % err3)
print("(4) they solve the linearised items 1-2 with u1 = [V, u0]: max error %.1e" % err4)
assert err3 < 1e-4 and err4 < 1e-3
print("ALL CHECKS PASSED")

# (5) the component form (Xi) of  [Xi, B0] - grad(Xi.B0) = 0,  div Xi = 0  used in Proposition 7.6 (B0 = grad(phi + f))
ff = lambda R, z: 0.3 * (R - 1) ** 3 - 0.2 * (R - 1) * z ** 2 + 0.15 * z ** 3 + 0.1 * (R - 1) ** 2 * z   # any f
nmode = 3
Af = lambda R, z: 0.4 + 0.3 * (R - 1) - 0.2 * z + 0.5 * (R - 1) * z + 0.1j * z * z
Pf = lambda R, z: -0.3 + 0.2j * (R - 1) + 0.7 * z - 0.4 * (R - 1) ** 2 + 0.6j * z * (R - 1)
Zf = lambda R, z: 0.1j + 0.5 * (R - 1) + 0.3 * z + 0.2j * (R - 1) ** 2 - 0.3 * z * z


def Xi(x):                      # real vector field  Re[(A e_R + R P e_phi + Z e_z) e^{i n phi}]
    R, p, z = cyl(x)
    e = np.exp(1j * nmode * p)
    vR, vp, vz = Af(R, z) * e, R * Pf(R, z) * e, Zf(R, z) * e
    return np.real(np.array([vR * np.cos(p) - vp * np.sin(p), vR * np.sin(p) + vp * np.cos(p), vz]))


chi0 = lambda x: phi(x) + ff(np.hypot(x[0], x[1]), x[2])
B0 = lambda x: grad(chi0, x)
dotp = lambda x: Xi(x) @ B0(x)
h2 = 1e-4


def d1(fun, R, z, w):
    return (fun(R + h2 * (w == 'R'), z + h2 * (w == 'z')) - fun(R - h2 * (w == 'R'), z - h2 * (w == 'z'))) / (2 * h2)


err5 = 0
for x in pts:
    R, p, z = cyl(x)
    lhs = bracket(Xi, B0, x) - grad(dotp, x)                  # Cartesian, finite differences
    divXi = np.trace(jac(Xi, x))
    fR, fz = d1(ff, R, z, 'R'), d1(ff, R, z, 'z')
    A, Pp, Z = Af(R, z), Pf(R, z), Zf(R, z)
    AR, Az, PR, Pz, ZR, Zz = (d1(Af, R, z, 'R'), d1(Af, R, z, 'z'), d1(Pf, R, z, 'R'), d1(Pf, R, z, 'z'),
                              d1(Zf, R, z, 'R'), d1(Zf, R, z, 'z'))
    n_ = nmode
    Ephi = R ** 3 * (fR * PR + fz * Pz) + 2j * n_ * R * Pp + 2 * A + 1j * n_ * R * (A * fR + Z * fz)
    ER = R ** 2 * (2 * fR * AR + fz * Az + fz * ZR) + 1j * n_ * A + R ** 2 * PR
    Ez = R ** 2 * (fR * ZR + 2 * fz * Zz + fR * Az) + 1j * n_ * Z + R ** 2 * Pz
    Ed = A + R * AR + 1j * n_ * R * Pp + R * Zz
    e = np.exp(1j * n_ * p)
    # [Xi,B0] - grad(Xi.B0) has contravariant components (-E_R/R^2, -E_phi/R^3, -E_z/R^2) e^{i n phi};  div Xi = E_d e^{i n phi}/R
    cR, cp, cz = np.real(-ER / R ** 2 * e), np.real(-Ephi / R ** 3 * e) * R, np.real(-Ez / R ** 2 * e)
    cart = np.array([cR * np.cos(p) - cp * np.sin(p), cR * np.sin(p) + cp * np.cos(p), cz])
    err5 = max(err5, np.max(np.abs(lhs - cart)), abs(divXi - np.real(Ed * e) / R))
print("(5) component form of the system (Xi) of Proposition 7.6 against Cartesian finite differences: max error %.1e" % err5)
assert err5 < 1e-3
print("CHECK (5) PASSED")
