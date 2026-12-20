"""Controls for tower.py at an X31 point: (1) negative control: perturb pp -> R_j nonzero;
(2) which constant directions lie in the kernel of the jet Jacobian (gauge check)."""
import sys, runpy
import numpy as np
sys.argv = ["x31_point.py", "1", "4"]
ns = runpy.run_path("swarm/M277/brief/x31_point.py")
from tower import Engine, P, DIRS, ND, rank_mod
E = Engine(24)
point, consts = ns["point"], dict(ns["consts"])
Rs = E.run(point, consts)
J = Rs[1:, :25].T
for name in DIRS:
    col = J[:, DIRS.index(name)]
    if not np.any(col % P):
        print("direction with zero column (R independent at this order):", name)
v = np.zeros(ND, dtype=np.int64); v[DIRS.index("c21")] = 1; v[DIRS.index("c03")] = 1
print("J (e_c21 + e_c03) == 0:", not np.any((J @ v) % P))
v = np.zeros(ND, dtype=np.int64); v[DIRS.index("c21")] = 1; v[DIRS.index("c03")] = P - 1
print("J (e_c21 - e_c03) == 0:", not np.any((J @ v) % P))
bad = dict(consts); bad["pp"] = (bad["pp"] + 1) % P
Rb = E.run(point, bad)
print("negative control (pp + 1): R_j values", [int(x) for x in Rb[0][:8]])
