"""Check of the period average of the strength along a line (condition 4 of proof.md section 9).

Field: potential Phi = z + eta Phi_1, Phi_1 = 2 Re(phi(x,y) e^{iz}), (Delta - 1) phi = 0, period L = 2 pi, in the
metric dx^2 + dy^2 + dz^2 / g, g = 1 - 2 eta^2 kappa x (the toroidal metric to the order needed, z = R_0 * angle,
kappa = eta^-2 / R_0).  Strength F = Phi_x^2 + Phi_y^2 + g Phi_z^2.  Along a line dz = g Phi_z ds, dPhi = F ds.
Prediction for the average of F in potential time over one period of the line through a:
    A = 1 + eta^2 ( 3 P2 - Ga - 2 kappa x ) + O(eta^3),   P2 = <Phi_1z^2> = 2 |phi|^2,  Ga = <|grad_a Phi_1|^2> = 2 |grad phi|^2.
Float64, DOP853 rtol 1e-13.  (Phi_1 is harmonic for g = 1; the O(eta^2) change of the Laplacian enters at eta^3.)
"""
import numpy as np
from scipy.integrate import solve_ivp
from flat_check import hel, gen


def average(fun, x0, y0, eta, kappa):
    def rhs(z, s):
        f, fx, fy = fun(s[0], s[1])
        e = np.exp(1j * z)
        px, py, pz = eta * 2 * (fx * e).real, eta * 2 * (fy * e).real, 1.0 + eta * 2 * (1j * f * e).real
        g = 1.0 - 2 * eta ** 2 * kappa * s[0]
        F = px * px + py * py + g * pz * pz
        w = F / (g * pz)
        return [px / (g * pz), py / (g * pz), w, F * w]
    sol = solve_ivp(rhs, [0.0, 2 * np.pi], [x0, y0, 0.0, 0.0], method='DOP853', rtol=1e-13, atol=1e-15)
    return sol.y[3, -1] / sol.y[2, -1]


def predict(fun, x, y, kappa):
    f, fx, fy = fun(x, y)
    return 3 * 2 * abs(f) ** 2 - 2 * (abs(fx) ** 2 + abs(fy) ** 2) - 2 * kappa * x


if __name__ == '__main__':
    pts = [(0.3, 0.1), (-0.2, 0.4), (0.5, -0.3)]
    etas = [0.02, 0.01, 0.005, 0.0025]
    for name, fun in (("hel", hel), ("gen", gen)):
        for kappa in (0.0, 0.7):
            print(f"== case {name}, kappa = {kappa}")
            for (x0, y0) in pts:
                pr = predict(fun, x0, y0, kappa)
                row = [f"{abs((average(fun, x0, y0, eta, kappa) - 1) / eta ** 2 - pr) / abs(pr):.3e}" for eta in etas]
                print(f"   point ({x0},{y0}): prediction {pr:+.6f}; rel. error at eta = {etas}: " + "  ".join(row))
