"""M292 Painleve III coordinates of a conic (float64).

(a, b, r) -> x = sqrt(a^2-b^2), U = log((a+b)/(a-b)); orbit: dU/ds = -2 r, dr/ds = (x^2/2) sinh U, s = log x.
As s -> -inf:  r -> r0,  U + 2 r0 s -> c0.   (r0, c0) are canonical: dr ^ dU = dr0 ^ dc0.
J := dU/dc0 at fixed r0 solves the linearised equation  J_ss + x^2 cosh(U) J = 0  with J -> 1 at s -> -inf.

Functions: monodromy(a,b,r) -> (r0, c0);  jacobi(a,b,r) -> (J at the point, number of zeros of J on (0,x]).
"""
import numpy as np
from scipy.integrate import solve_ivp

S0 = np.log(1e-40)      # deep start: the tail terms are x^{2-2|r0|}, slow for |r0| near 1


def to_xU(a, b):
    return np.sqrt(a*a - b*b), np.log((a + b)/(a - b))


def _tail(U, rr, s):
    """leading correction at small x: r - r0 = p^2/(2(1-r0)) - q^2/(2(1+r0)); U + 2 r0 s - c0 = -(p^2/(1-r0)^2 + q^2/(1+r0)^2)/2 ... """
    x = np.exp(s)
    p, q = 0.5*x*np.exp(U/2), 0.5*x*np.exp(-U/2)
    r0 = rr
    for _ in range(60):
        r0 = rr - p*p/(2*(1 - r0)) + q*q/(2*(1 + r0))
    # U_s = -2 r  =>  U = c0 - 2 r0 s - p^2/(2(1-r0)^2) - q^2/(2(1+r0)^2) + ...
    c0 = U + 2*r0*s + p*p/(2*(1 - r0)**2) + q*q/(2*(1 + r0)**2)
    return r0, c0


def monodromy(a, b, r, s0=S0):
    x, U = to_xU(a, b)
    def rhs(s, y):
        return [-2*y[1], 0.5*np.exp(2*s)*np.sinh(y[0])]
    sol = solve_ivp(rhs, (np.log(x), s0), [U, r], method='DOP853', rtol=1e-13, atol=1e-14)
    return _tail(sol.y[0, -1], sol.y[1, -1], s0)


def forward(r0, c0, x1, s0=S0, dense=False):
    """Integrate (U, r, J, rJ) from s0 to log x1 with exponent r0 and constant c0."""
    # start values with the leading corrections
    x = np.exp(s0)
    P2 = 0.25*np.exp(c0)*x**(2 - 2*r0)       # p^2
    Q2 = 0.25*np.exp(-c0)*x**(2 + 2*r0)      # q^2
    U = c0 - 2*r0*s0 - P2/(2*(1 - r0)**2) - Q2/(2*(1 + r0)**2)
    r = r0 + P2/(2*(1 - r0)) - Q2/(2*(1 + r0))
    # derivative with respect to c0 at fixed r0
    J = 1 - P2/(2*(1 - r0)**2) + Q2/(2*(1 + r0)**2)
    rJ = P2/(2*(1 - r0)) + Q2/(2*(1 + r0))
    def rhs(s, y):
        e = 0.5*np.exp(2*s)
        return [-2*y[1], e*np.sinh(y[0]), -2*y[3], e*np.cosh(y[0])*y[2]]
    sol = solve_ivp(rhs, (s0, np.log(x1)), [U, r, J, rJ], method='DOP853', rtol=1e-12, atol=1e-13,
                    dense_output=True)
    return sol


def jacobi(a, b, r):
    r0, c0 = monodromy(a, b, r)
    x, U = to_xU(a, b)
    sol = forward(r0, c0, x)
    Js = sol.y[2]
    nz = int(np.sum(Js[:-1]*Js[1:] < 0))
    return sol.y[2, -1], nz, (sol.y[0, -1] - U, sol.y[1, -1] - r), r0, c0
