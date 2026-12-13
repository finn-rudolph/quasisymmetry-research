"""Usage example for closure.py (M178). Run from the repository root:
    swarm/M178/run.sh swarm/M178/example.py        (or swarm/sw run M178 swarm/M178/example.py)
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closure import closure, phi_convention, screw_residuals  # noqa: E402

# 1. Arclength data (t = s, T = L). k and tau: vectorised callables of s, or constants.
#    One full turn of the helix k = tau = 1: the frame returns, the position drifts by pi along (T0 + B0)/sqrt 2.
print(closure(1.0, 1.0, 2 * math.pi / math.sqrt(2)).summary(), '\n')

# 2. A general parameter with speed g = ds/dt: the planar control in tangent angle theta.
#    Position returns, the frame is a half-turn about B0; the screw says two repetitions close.
g = lambda th: 1 - (5 / 9) * np.cos(2 * th / 3)
rep = closure(lambda th: 1 / g(th), 0.0, 3 * math.pi, speed=g)
print(rep.summary(), '\n')

# 3. S6's convention phi = 2 pi s/L0 for one data period L0, circuit of n periods (here X31, rho = 1/5).
ex = json.loads(Path('swarm/X31/runs/closure_mp.json').read_text())[1]
A, nu, I2 = (float(ex[key]) for key in ('A', 'nu', 'I2'))
L0 = math.pi / nu                                           # one intrinsic period in arclength
kphi = lambda p: np.sqrt(A + math.sqrt(A * A - 1) * np.cos(p))   # cos(2 nu s) = cos(phi)
tauphi = lambda p: I2 - nu / kphi(p) ** 2
for n in (1, 3):
    rep = closure(**phi_convention(kphi, tauphi, L0, n))
    print(f'n = {n}: |dX|/L = {rep.pos:.3e}, theta/pi = {rep.theta / math.pi:.15f}, verdict {rep.verdict}, '
          f'repetitions to close {rep.repetitions_to_close()}')

# 4. Search residuals on ONE period for a q-fold closed curve (two conditions instead of six):
print('screw residuals (pitch/L, theta - 2pi/3) for p/q = 1/3:',
      screw_residuals(kphi, tauphi, 2 * math.pi, 1, 3, speed=L0 / (2 * math.pi)))
