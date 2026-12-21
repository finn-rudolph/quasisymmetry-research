"""M292 check 7b: refinement of connection.py. Start at s0 = log(1e-30) (needed for |r0| near 1) and compare the
window mean of the energy at X = 3000 and X = 12000; the difference to the guess should shrink like 1/X."""
import sys
import numpy as np
sys.path.insert(0, 'swarm/M292')
from p3 import forward
from connection import guess

def measured(r0, c0, X, s0):
    sol = forward(r0, c0, X, s0=s0)
    s = np.linspace(np.log(X/3), np.log(X), 40001)
    U, r = sol.sol(s)[:2]
    x = np.exp(s)
    e = 4*r*r/x + 2*x*(np.cosh(U) - 1)
    return e.mean()

print(" r0      c0      guess        meas(X=3000)-guess   meas(X=12000)-guess   ratio")
for r0, c0 in [(0.5, 0.5), (0.7, 3.0), (-0.3, -1.5), (-0.85, 0.0), (-0.85, -1.5), (0.85, 0.5), (0.95, 0.0)]:
    g, _ = guess(r0, c0)
    s0 = np.log(1e-30) if abs(r0) > 0.75 else np.log(1e-8)
    d1 = measured(r0, c0, 3000.0, s0) - g
    d2 = measured(r0, c0, 12000.0, s0) - g
    print(f" {r0:+.2f}  {c0:+.2f}   {g:.8f}   {d1:+.3e}   {d2:+.3e}   {d1/d2:.2f}")
