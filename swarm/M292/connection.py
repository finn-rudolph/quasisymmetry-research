"""M292 check 7 (numerical test of a guessed formula; CLAIM at most): amplitude at x -> infinity.

Along an orbit of  U'' + U'/x + sinh U = 0  with  U = -2 r0 log x + c0 + o(1)  at 0, the solution oscillates at
infinity with  x (U^2 + U_x^2) -> c^2.  The linear regime (U = c1 J0 + c2 Y0) gives
    c^2 = (2/pi) (pi^2 r0^2 + c1^2),   c1 = c0 + 2 r0 (gamma - log 2).
Guess for the exact connection formula (the natural completion, of the type known for Painleve III):
    c^2 = (16/pi) log( cosh(c0'/2) / cos(pi r0/2) ),
    c0' = c0 - 6 r0 log 2 + 2 log( Gamma((1-r0)/2) / Gamma((1+r0)/2) ).
The script measures c^2 from the energy  x (U_x^2 + 2 cosh U - 2)  at large x and compares.
"""
import sys
import numpy as np
from scipy.special import gammaln

sys.path.insert(0, 'swarm/M292')
from p3 import forward


def guess(r0, c0):
    c0p = c0 - 6*r0*np.log(2) + 2*(gammaln((1 - r0)/2) - gammaln((1 + r0)/2))
    return 16/np.pi*np.log(np.cosh(c0p/2)/np.cos(np.pi*r0/2)), c0p


def measured(r0, c0, X=3000.0):
    sol = forward(r0, c0, X)
    s = np.linspace(np.log(X/3), np.log(X), 20001)
    U, r = sol.sol(s)[:2]
    x = np.exp(s)
    e = 4*r*r/x + 2*x*(np.cosh(U) - 1)
    # the energy still oscillates at relative order 1/x; average over the window
    return e.mean(), e.std()


def main():
    worst = 0
    print(" r0      c0      c^2 measured (std)        c^2 guess      rel.diff   linear formula")
    for r0 in (0.0, 0.1, -0.3, 0.5, 0.7, -0.85):
        for c0 in (0.0, 0.5, -1.5, 3.0):
            m, sd = measured(r0, c0)
            g, c0p = guess(r0, c0)
            lin = 2/np.pi*(np.pi**2*r0**2 + (c0 + 2*r0*(np.euler_gamma - np.log(2)))**2)
            rel = abs(m - g)/max(abs(g), 1e-12)
            worst = max(worst, rel)
            print(f" {r0:+.2f}  {c0:+.2f}   {m:.8f} ({sd:.1e})   {g:.8f}   {rel:.1e}   {lin:.6f}")
    print(f"max relative difference measured/guess: {worst:.2e}")


if __name__ == '__main__':
    main()
