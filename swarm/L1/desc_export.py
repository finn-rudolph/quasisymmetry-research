"""Export what lead 1 needs from DESC's precise QA / QH (Landreman & Paul 2022, vacuum) to swarm/L1/<name>.npz:
B (Cartesian) at random points on shells rho = 0.1..1.0 in half a field period, boundary and axis Fourier data.
(Copied from swarm/ORCH/lead1/desc_export.py and changed: shells instead of uniform volume, output path, Fourier data.)

Run:  SW_VENV=desc swarm/sw run L1 swarm/L1/desc_export.py precise_QA [points_per_shell]
"""
import sys, warnings, time
import numpy as np
warnings.filterwarnings("ignore")
from desc.examples import get
from desc.grid import Grid

name = sys.argv[1] if len(sys.argv) > 1 else "precise_QA"
PS = int(sys.argv[2]) if len(sys.argv) > 2 else 400
t0 = time.time()
eq = get(name)
if hasattr(eq, "__len__"):
    eq = eq[-1]
NFP = eq.NFP
rng = np.random.default_rng(11)
shells = np.round(np.arange(1, 11) * 0.1, 2)
rho = np.repeat(shells, PS)
th = 2 * np.pi * rng.random(rho.size)
ze = np.pi / NFP * rng.random(rho.size)
out = dict(X=[], B=[], modB=[])
for i in range(0, rho.size, 1000):
    nodes = np.stack([rho[i:i + 1000], th[i:i + 1000], ze[i:i + 1000]], 1)
    d = eq.compute(["X", "Y", "Z", "B", "|B|", "phi"], grid=Grid(nodes, sort=False))
    X = np.stack([d["X"], d["Y"], d["Z"]], 1)
    Bc = np.asarray(d["B"])                                   # (R, phi, Z) components
    ph = np.arctan2(X[:, 1], X[:, 0])
    out["X"].append(X)
    out["B"].append(np.stack([Bc[:, 0] * np.cos(ph) - Bc[:, 1] * np.sin(ph), Bc[:, 0] * np.sin(ph) + Bc[:, 1] * np.cos(ph), Bc[:, 2]], 1))
    out["modB"].append(np.asarray(d["|B|"]))
    print("chunk", i, "%.0fs" % (time.time() - t0), flush=True)
out = {k: np.concatenate(v) for k, v in out.items()}
s = eq.surface
np.savez(f"swarm/L1/{name}.npz", NFP=NFP, rho=rho, theta=th, zeta=ze, X=out["X"], B=out["B"], modB=out["modB"],
         R_lmn=np.asarray(s.R_lmn), R_modes=np.asarray(s.R_basis.modes), Z_lmn=np.asarray(s.Z_lmn), Z_modes=np.asarray(s.Z_basis.modes),
         Ra_n=np.asarray(eq.axis.R_n), Ra_modes=np.asarray(eq.axis.R_basis.modes), Za_n=np.asarray(eq.axis.Z_n), Za_modes=np.asarray(eq.axis.Z_basis.modes))
print(name, "NFP", NFP, "points", rho.size, "|B| range %.3f %.3f" % (out["modB"].min(), out["modB"].max()),
      "| |B|-|Bcart| max %.1e" % np.max(np.abs(out["modB"] - np.linalg.norm(out["B"], axis=1))), "%.0fs" % (time.time() - t0))
