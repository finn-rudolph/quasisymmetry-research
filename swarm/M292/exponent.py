"""M292 check 3 (numerical, float64): the meeting angle is the exponent at x = 0 of the Painleve III orbit.

Isomonodromic flow (isomono.py):  da/dr = 1/b - r/a,  db/dr = 1/a - r/b.
With x = sqrt(a^2-b^2), U = log((a+b)/(a-b)):   U_x = -2 r/x,  r_x = (x/2) sinh U,
i.e.  U_xx + U_x/x + sinh U = 0  (radial sinh-Gordon, Painleve III of type D6 at theta_0 = theta_inf = 0).
Claim: along the orbit, as x -> 0, r -> r0 in (-1,1) (U ~ -2 r0 log x), a, b -> 0, and
        Theta(a, b, r) = (pi/2) (1 + r0).
Test: integrate the orbit from (a,b,r) down to small x, read r0 (with the leading correction
r - r0 ~ p^2/(2(1-r0)) - q^2/(2(1+r0)), p=(a+b)/2, q=(a-b)/2), compare with Theta from the frame (lib.cell).
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, 'swarm/M292')
from lib import cell, abr


def r0_of(a, b, r, xend=1e-7):
    x1 = np.sqrt(a*a - b*b)
    U1 = np.log((a + b)/(a - b))
    # s = log x as the variable: dU/ds = -2 r, dr/ds = (x^2/2) sinh U
    def rhs(s, y):
        return [-2*y[1], 0.5*np.exp(2*s)*np.sinh(y[0])]
    sol = solve_ivp(rhs, (np.log(x1), np.log(xend)), [U1, r], method='DOP853', rtol=1e-13, atol=1e-14)
    U, rr = sol.y[:, -1]
    x = xend
    p, q = 0.5*x*np.exp(U/2), 0.5*x*np.exp(-U/2)
    r0 = rr
    for _ in range(50):
        r0 = rr - p*p/(2*(1 - r0)) + q*q/(2*(1 + r0))
    return r0, p, q


def main():
    rng = np.random.default_rng(1)
    pts = [(1.7, 0.6, 0.47), (3.1, 0.25, -0.8), (1.2, 1.0, 0.35), (6.0, 0.4, 0.2), (2.5, 1.5, -0.3),
           (9.0, 0.7, 0.55)]
    # the two M23 meeting points on Gamma_0 (A, omega, alpha=I2) and the brief's two test points
    for A, w, al in [(1.5694991569, 0.7200682861, 0.3608938253), (2.8830015231, 0.4409837858, 0.2740596437),
                     (1.9206, 0.8136, 0.3840), (5.3, 0.2, -0.7)]:
        pts.append(abr(A, w, al))
    for _ in range(6):
        a = rng.uniform(0.5, 6); b = rng.uniform(0.05, 1)*a; r = rng.uniform(-1.5, 1.5)
        pts.append((a, b, r))
    worst = 0
    for a, b, r in pts:
        c, z, e, Y, M = cell(a, b, r)
        th = np.arccos(np.clip(c, -1, 1))
        r0, p, q = r0_of(a, b, r)
        pred = 0.5*np.pi*(1 + r0)
        d = abs(th - pred)
        worst = max(worst, d)
        print(f'a={a:.6f} b={b:.6f} r={r:+.6f}: Theta/pi={th/np.pi:.11f}  (1+r0)/2={(1+r0)/2:.11f}  '
              f'diff={d/np.pi:.1e}  pitch={z:+.3e}')
    print(f'max |Theta - (pi/2)(1+r0)| = {worst:.2e}')


if __name__ == '__main__':
    main()
