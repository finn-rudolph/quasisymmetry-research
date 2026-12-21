"""M292 check 6 (numerical, float64): closed curves of the conic family from zeros of the Jacobi field.

Claim: closed curves of the family (up to similarity and reflection) correspond to triples (p/q, c0, m):
exponent r0 = 2p/q - 1, orbit constant c0 in R, and the m-th zero x_m of J on that orbit.
For a few (p/q, c0) this script finds the first zeros of J, maps the point back to (A, omega, alpha)
(normalised k_max k_min = 1) and checks with the frame integration (lib.cell) that Theta/pi = p/q and pitch = 0.
A point with U < 0 (b < 0) is replaced by its mirror image (U, r) -> (-U, -r), for which Theta -> pi - Theta.
"""
import sys
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, 'swarm/M292')
from lib import cell
from p3 import forward


def main():
    print(" p/q   c0     m  x_m        U          r          | A          omega      alpha      | Theta/pi(frame)  pitch(frame)")
    worst = 0.0
    for (p, q) in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5), (1, 7)]:
        r0 = 2*p/q - 1
        for c0 in (-1.0, 0.3, 2.0):
            sol = forward(r0, c0, 14.0)
            s = np.linspace(np.log(0.05), np.log(14.0), 4000)
            Jv = sol.sol(s)[2]
            idx = np.where(Jv[:-1]*Jv[1:] < 0)[0][:3]
            for m, i in enumerate(idx, 1):
                sz = brentq(lambda t: sol.sol(t)[2], s[i], s[i+1], xtol=1e-14)
                U, r = sol.sol(sz)[:2]
                x = np.exp(sz)
                pp, qq = 0.5*x*np.exp(U/2), 0.5*x*np.exp(-U/2)
                a, b = pp + qq, pp - qq
                mirror = b < 0
                if mirror:
                    b, r = -b, -r
                om = 1/np.sqrt(a*b); A = (a*a + b*b)/(2*a*b); al = r*om
                c, z, e, Y, M = cell(a, b, r, rtol=1e-13)
                th = np.arccos(np.clip(c, -1, 1))/np.pi
                want = p/q if not mirror else 1 - p/q
                worst = max(worst, abs(th - want), abs(z))
                print(f" {p}/{q}  {c0:+.1f}  {m}  {x:<9.6f}  {U:+.6f}  {r:+.6f}  | {A:<10.6f} {om:<10.6f} {al:<+10.6f} | "
                      f"{th:.10f} ({'mirror, ' if mirror else ''}want {want:.10f})  {z:+.1e}")
    print(f"max deviation (angle/pi or pitch): {worst:.1e}")


if __name__ == '__main__':
    main()
