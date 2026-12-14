"""Referee check for X181: evaluate the P6 recursion of the blind packet on the X87 helix.

Written from the comment-free Lean definitions (QS/Defs/DiskPolynomial, PressureSources,
PressureShape, PressureRows, PressureProfiles), not from any exporter. Constant axial data,
so the coefficientwise derivative D is zero. Exact rational arithmetic.

Run from the repository root:
    swarm/sw run X181 swarm/X181/review/helix_check.py
"""
import sys

import sympy as sp

u, v = sp.symbols("u v")
Q = sp.Rational
q = u**2 + v**2


def poly(f):
    return sp.Poly(sp.expand(f), u, v)


def degree_part(f, m):
    return sp.Add(*[c * u**i * v**j for (i, j), c in poly(f).terms() if i + j == m])


def through(f, m):
    return sp.Add(*[c * u**i * v**j for (i, j), c in poly(f).terms() if i + j <= m])


def coeff(f, i, j):
    return poly(f).coeff_monomial(u**i * v**j)


def du(f):
    return sp.diff(f, u)


def dv(f):
    return sp.diff(f, v)


def R(f):
    return sp.expand(u * dv(f) - v * du(f))


def integral_v(f):
    return sp.Add(*[c / (j + 1) * u**i * v**(j + 1) for (i, j), c in poly(f).terms()])


def mean2(s):
    return Q(1, 2) * (coeff(s, 2, 0) + coeff(s, 0, 2))


def mean4(s):
    return Q(1, 8) * (3 * coeff(s, 4, 0) + coeff(s, 2, 2) + 3 * coeff(s, 0, 4))


def dot(a, b):
    return sp.expand(a[0] * b[0] + a[1] * b[1] + a[2] * b[2])


def det(a, b, c):
    return sp.expand((a[1] * b[2] - a[2] * b[1]) * c[0] + (a[2] * b[0] - a[0] * b[2]) * c[1]
                     + (a[0] * b[1] - a[1] * b[0]) * c[2])


class Data:
    def __init__(self, b, n, I2, I4, I6, j2, j4, pp, pp2, pp4, k, tau, sigma):
        self.b, self.n = b, n
        self.I2, self.I4, self.I6 = I2, I4, I6
        self.j2, self.j4 = j2, j4
        self.pp, self.pp2, self.pp4 = pp, pp2, pp4
        self.k, self.tau, self.sigma = k, tau, sigma

    # PressureSources
    def strength(self):
        return 1 + u + sp.Add(*[self.b.get((m - j, j), 0) * u**(m - j) * v**j
                                for m in range(2, 6) for j in range(m + 1)])

    def inv_strength_sq(self):
        s = self.strength()
        return through(sp.Add(*[(-1)**a * (a + 1) * (s - 1)**a for a in range(6)]), 5)

    def angular(self):
        return self.I2 + self.I4 * q + self.I6 * q**2

    def speed(self):
        return self.n + self.j2 * q + self.j4 * q**2

    def pressure_slope(self):
        return self.pp + self.pp2 * q + self.pp4 * q**2

    def combined(self):
        inv = self.inv_strength_sq()
        h2 = 1 - Q(1, 2) * self.pp * q
        mu2 = mean2(inv * h2)
        h4 = h2 + Q(1, 4) * ((2 * self.j2 * self.I2 - self.pp2) - self.pp * mu2) * q**2
        mu4 = mean4(inv * h4)
        return h4 + Q(1, 6) * ((2 * self.j2 * self.I4 + 4 * self.j4 * self.I2 - self.pp4)
                               - self.pp * mu4 - self.pp2 * mu2) * q**3

    def longitudinal(self):
        return through(self.combined() - self.speed() * q * self.angular(), 6)

    def density(self):
        return through(self.inv_strength_sq() * self.combined(), 5)

    def angular_inverse(self, f):
        f1, f2, f3, f4 = (degree_part(f, m) for m in (1, 2, 3, 4))
        return (-R(f1) - Q(1, 4) * R(f2)
                - Q(1, 9) * (10 * R(f3) + R(R(R(f3))))
                - Q(1, 64) * (20 * R(f4) + R(R(R(f4)))))

    def particular(self):
        s = self.density()
        f = self.pressure_slope() * (s - 1 - mean2(s) * q - mean4(s) * q**2)
        return through((1 / self.n - self.j2 / self.n**2 * q) * self.angular_inverse(f), 4)

    def radial(self):
        return self.particular()  # no transported pairs in this control

    # PressureShape, with D = 0
    def Xl(self, X):
        N, L, T = X
        return (self.k * T - self.tau * L, self.tau * N, 1 - self.k * N)

    def W(self, X):
        F, s = self.Xl(X), self.speed()
        return tuple(F[i] + s * R(X[i]) for i in range(3))

    def Pu(self, X):
        W, Xu = self.W(X), tuple(du(c) for c in X)
        return dot(W, Xu) - self.density() * (u * self.radial() - v * self.angular())

    def Pv(self, X):
        W, Xv = self.W(X), tuple(dv(c) for c in X)
        return dot(W, Xv) - self.density() * (v * self.radial() + u * self.angular())

    def euler(self, X):
        return u * self.Pu(X) + v * self.Pv(X)

    def long_residual(self, X):
        return dot(self.W(X), self.Xl(X)) - self.density() * self.longitudinal()

    def jac_residual(self, X):
        Xu, Xv = tuple(du(c) for c in X), tuple(dv(c) for c in X)
        return det(Xu, Xv, self.Xl(X)) - self.density()

    def terminal(self, X, m):
        return Q(1, m + 1) * degree_part(du(self.Pv(X)) - dv(self.Pu(X)), m - 1)

    def column(self, X, m, i):
        return coeff(self.terminal(X, m), m - 1 - i, i)

    def leading(self):
        return (u / self.k, self.k * (self.sigma * u + v), sp.Integer(0))

    def before_free(self, m, X):
        N, L, T = X
        T = T - Q(1, m) * degree_part(self.euler(X), m)
        N = N + degree_part(self.long_residual((N, L, T)), m) / (2 * self.k)
        L = L - self.k * integral_v(degree_part(self.jac_residual((N, L, T)), m - 1))
        return (N, L, T)

    def free(self, m, X):
        return (m + 1) * self.column(X, m, 1) / (m * (m - 1) * self.n * self.k)

    def shape(self, m):
        X = self.leading()
        for step in range(2, m + 1):
            Y = self.before_free(step, X)
            X = (Y[0], Y[1] + self.free(step, Y) * u**step, Y[2])
        return X

    # PressureRows
    def C(self, m, i):
        return sp.nsimplify(self.column(self.shape(m), m, i))

    def Qrow(self, m):
        return (m - 1) * self.n * self.C(m, 0)

    def riccati(self):
        k2 = self.k**2
        return 2 * self.tau + self.n * (1 / k2 + k2 * (1 + self.sigma**2)) - 2 * self.I2

    def rows(self):
        out = {"Riccati": self.riccati()}
        for m in range(2, 6):
            out[f"Q{m}"] = self.Qrow(m)
            out[f"pivot C{m}1"] = self.C(m, 1)
            for i in range(2, m):
                out[f"C{m}{i}"] = self.C(m, i)
        return out


def helix(**change):
    # swarm/X87/helix.txt, line 15; every unlisted profile coefficient is zero, so b(0,3) = 0.
    b = {(2, 0): Q(-3, 2), (3, 0): Q(-13, 3), (4, 0): Q(-2311, 72), (2, 2): Q(829, 6),
         (5, 0): Q(-28607, 120), (3, 2): Q(45181, 24)}
    args = dict(b=b, n=Q(1), I2=Q(2), I4=Q(0), I6=Q(0), j2=Q(1, 4), j4=Q(-4235, 32),
                pp=Q(1), pp2=Q(0), pp4=Q(0), k=Q(1), tau=Q(1), sigma=Q(0))
    args.update(change)
    return Data(**args)


def main():
    d = helix()
    rows = d.rows()
    for name, value in rows.items():
        print(f"{name:12s} {value}")
    ok = all(value == 0 for value in rows.values())
    print("b(0,3) =", d.b.get((0, 3), 0), "; j2*j4 =", d.j2 * d.j4)
    if not ok:
        print("HELIX_FAILS")
        return 1

    # The check is not vacuous: each single change below must break some row.
    controls = {"tau=2": dict(tau=Q(2)), "j4=0": dict(j4=Q(0)), "pp=0": dict(pp=Q(0)),
                "b03=1": dict(b={**d.b, (0, 3): Q(1)})}
    for label, change in controls.items():
        bad = {name: value for name, value in helix(**change).rows().items() if value != 0}
        print(f"control {label}: nonzero rows {sorted(bad)}")
        if not bad:
            print("CONTROL_NOT_SENSITIVE")
            return 1
    print("HELIX_P6_PASS")
    return 0


if __name__ == "__main__":
    try:
        code = main()
    except Exception as error:  # an unfinished run is not a result
        print("no answer:", repr(error))
        code = 3
    sys.exit(code)
