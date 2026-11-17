"""Export what lead 1 needs from DESC's precise QA / QH (Landreman & Paul 2022, vacuum) to an npz file:
boundary and axis Fourier data, and B (Cartesian) at random volume points in one half field period.

Run:  .venv-desc/bin/python swarm/ORCH/lead1/desc_export.py precise_QA
"""
import sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
from desc.examples import get
from desc.grid import Grid, LinearGrid

name = sys.argv[1] if len(sys.argv) > 1 else "precise_QA"
eq = get(name)
if hasattr(eq, "__len__"):
    eq = eq[-1]
NFP = eq.NFP
rng = np.random.default_rng(11)


def cart(rho, th, ze, keys=("X", "Y", "Z", "B")):
    nodes = np.stack([rho, th, ze], 1)
    d = eq.compute(list(keys), grid=Grid(nodes, sort=False))
    X = np.stack([d["X"], d["Y"], d["Z"]], 1)
    out = dict(X=X)
    if "B" in keys:
        Bc = np.asarray(d["B"])                       # (R, phi, Z) components
        ph = np.arctan2(X[:, 1], X[:, 0])
        out["B"] = np.stack([Bc[:, 0] * np.cos(ph) - Bc[:, 1] * np.sin(ph),
                             Bc[:, 0] * np.sin(ph) + Bc[:, 1] * np.cos(ph), Bc[:, 2]], 1)
    return out


# volume points in half a field period (stellarator symmetry gives the other half), density ~ rho
P = 6000
rho = np.sqrt(rng.random(P)) * 0.999 + 1e-3
th = 2 * np.pi * rng.random(P)
ze = np.pi / NFP * rng.random(P)
v = cart(rho, th, ze)

# boundary Fourier data on a fine grid (used to build the winding surface)
ntb, nzb = 64, 64 * NFP
g = LinearGrid(rho=np.array([1.0]), theta=ntb, zeta=nzb, NFP=1, sym=False)
db = eq.compute(["R", "Z", "phi"], grid=g)
gb = np.asarray(g.nodes)
ga = LinearGrid(rho=np.array([0.0]), theta=1, zeta=nzb, NFP=1, sym=False)
da = eq.compute(["R", "Z"], grid=ga)

np.savez(f"swarm/ORCH/lead1/{name}.npz", NFP=NFP, rho=rho, theta=th, zeta=ze, X=v["X"], B=v["B"],
         bR=np.asarray(db["R"]).reshape(nzb, ntb), bZ=np.asarray(db["Z"]).reshape(nzb, ntb),
         bth=gb[:, 1].reshape(nzb, ntb), bze=gb[:, 2].reshape(nzb, ntb), bphi=np.asarray(db["phi"]).reshape(nzb, ntb),
         aR=np.asarray(da["R"]), aZ=np.asarray(da["Z"]), aze=np.asarray(ga.nodes)[:, 2])
print(name, "NFP", NFP, "points", P, "|B| range %.3f %.3f" % tuple(np.percentile(np.linalg.norm(v["B"], axis=1), [0, 100])))
print("phi == zeta on boundary grid:", np.max(np.abs(np.asarray(db["phi"]) - gb[:, 2])))
