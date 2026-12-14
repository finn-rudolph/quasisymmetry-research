"""Check of the flat second-order return formula used in Proposition 9 (proof.md, sections 5 and 8).

Field B = grad(z + eta Phi_1), Phi_1 = 2 Re(phi(x,y) e^{iz}), (Delta - 1) phi = 0, period L = 2 pi (k = 1).
Prediction: P = id + L eta^2 (d_y psi_2, -d_x psi_2) + O(eta^3), psi_2 = 2 J[phi], J = |phi_w|^2 - |phi_wbar|^2.
Cases:  hel   phi = I_1(r) e^{i theta}                 (helical symmetry; rotation, no closure)
        gen   phi = e^x + i exp(x cos a + y sin a)       (generic, J not harmonic)
        exo   phi = A e^x + i y e^{-x}                   (J = Re A constant: closure to second order, not totally real)
        mir   phi = e^{0.3 i} (cosh x cos(0.6 y) ...)    (totally real up to a phase: mirror class, P = id exactly)
Float64, DOP853 rtol 1e-13.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import iv

A = 0.7 + 0.4j
ANG = 1.1


def hel(x, y):
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    f = iv(1, r) * np.exp(1j * th)
    fw = 0.5 * iv(0, r)
    fwb = 0.5 * iv(2, r) * np.exp(2j * th)
    return f, fw + fwb, 1j * (fw - fwb)


def gen(x, y):
    e1 = np.exp(x)
    e2 = np.exp(x * np.cos(ANG) + y * np.sin(ANG))
    return e1 + 1j * e2, e1 + 1j * np.cos(ANG) * e2, 1j * np.sin(ANG) * e2


def exo(x, y):
    return A * np.exp(x) + 1j * y * np.exp(-x), A * np.exp(x) - 1j * y * np.exp(-x), 1j * np.exp(-x)


def mir(x, y):
    c = np.exp(0.3j)
    b = np.sqrt(1.0 + 0.36)  # cosh(b x) cos(0.6 y): b^2 - 0.36 = 1
    return (c * np.cosh(b * x) * np.cos(0.6 * y), c * b * np.sinh(b * x) * np.cos(0.6 * y),
            -c * 0.6 * np.cosh(b * x) * np.sin(0.6 * y))


def jac(fun, x, y):
    _, fx, fy = fun(x, y)
    return (np.conj(fx) * fy).imag  # = Re fx Im fy - Im fx Re fy


def predict(fun, x, y, h=1e-4):
    px = (jac(fun, x + h, y) - jac(fun, x - h, y)) / (2 * h)
    py = (jac(fun, x, y + h) - jac(fun, x, y - h)) / (2 * h)
    return 2 * np.pi * 2 * np.array([py, -px])  # L (d_y psi_2, -d_x psi_2), psi_2 = 2 J


def ret(fun, x0, y0, eta):
    def rhs(z, s):
        f, fx, fy = fun(s[0], s[1])
        e = np.exp(1j * z)
        den = 1.0 + eta * 2 * (1j * f * e).real
        return [eta * 2 * (fx * e).real / den, eta * 2 * (fy * e).real / den]
    sol = solve_ivp(rhs, [0.0, 2 * np.pi], [x0, y0], method='DOP853', rtol=1e-13, atol=1e-15)
    return sol.y[:, -1] - np.array([x0, y0])


if __name__ == '__main__':
    pts = [(0.3, 0.1), (-0.2, 0.4), (0.5, -0.3)]
    etas = [0.02, 0.01, 0.005, 0.0025]
    for name, fun in (("hel", hel), ("gen", gen), ("exo", exo), ("mir", mir)):
        print(f"== case {name}")
        for (x0, y0) in pts:
            pr = predict(fun, x0, y0)
            row = []
            for eta in etas:
                d = ret(fun, x0, y0, eta)
                if np.linalg.norm(pr) > 1e-8:
                    row.append(f"{np.linalg.norm(d / eta ** 2 - pr) / np.linalg.norm(pr):.3e}")
                else:
                    row.append(f"{np.linalg.norm(d) / eta ** 3:.4e}")
            what = "rel. error of the prediction" if np.linalg.norm(pr) > 1e-8 else "|P - id| / eta^3"
            print(f"   point ({x0:+.1f},{y0:+.1f}): |prediction| = {np.linalg.norm(pr):.4e};  {what} at eta = "
                  f"{etas}:  " + "  ".join(row))
