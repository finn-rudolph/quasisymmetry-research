"""Float64 pilot for M178. Run from the repository root with
SW_MEM_GB=1 swarm/sw run M178 swarm/M178/brief/pilot.py
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

example = json.loads(Path("swarm/X31/runs/closure_mp.json").read_text())[1]
A, nu, I2 = (float(example[k]) for k in ("A", "nu", "I2"))
pi = math.pi
print("case, parameter endpoint, |dx|, Frobenius norm of R-I")
for case, ends in (("X31-rho=1/5", [pi/nu, 3*pi/nu]),
                   ("helix", [2*pi/math.sqrt(2)]),
                   ("planar", [3*pi])):
    def rhs(t, y):
        # The planar example uses turning angle t. Others use arclength.
        T, N, B = y[3:].reshape(3, 3)
        if case == "planar":
            ds = 1 - (5/9)*math.cos(2*t/3)
            return np.concatenate((ds*T, N, -T, np.zeros(3)))
        if case == "helix":
            k = tau = 1
        else:
            k2 = A + math.sqrt(A*A-1)*math.cos(2*nu*t)
            k, tau = math.sqrt(k2), I2 - nu/k2
        return np.concatenate((T, k*N, -k*T + tau*B, -tau*N))

    initial = np.concatenate((np.zeros(3), np.eye(3).ravel()))
    sol = solve_ivp(rhs, [0, ends[-1]], initial, method="DOP853", t_eval=ends,
                    rtol=1e-13, atol=1e-15)
    if not sol.success:
        print(sol.message)
        raise SystemExit(3)
    for t, y in zip(sol.t, sol.y.T):
        print(case, "%.12f" % t, "%.12g" % np.linalg.norm(y[:3]),
              "%.12g" % np.linalg.norm(y[3:] - initial[3:]))
