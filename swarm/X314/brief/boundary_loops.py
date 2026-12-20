"""X314 brief: locate the interior nodal loops reported for n = 3, curve 4 of outer_kernel_n3_K40.txt.

Prints diameter and distance to the outer curve of each closed nodal loop of W_3 h, for the inner region
shrunk to 94 and 85 percent, and the rms of W on the outer curve relative to the interior (kernel accuracy).
Usage: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X314 swarm/X314/brief/boundary_loops.py > swarm/X314/brief/boundary_loops.txt
"""
import sys
sys.path.insert(0, "swarm/X314/brief")
import outer_kernel as ok
import numpy as np
from matplotlib.path import Path
rng = np.random.default_rng(20261220)
for c in range(10): ok.random_curve(rng)          # n = 2 curves
for c in range(4): Rc, zc, a = ok.random_curve(rng)  # n = 3 curves 1..4
n, K = 3, 40
Wb, Ub = ok.W_basis(n, K)
ds = np.hypot(np.diff(np.r_[Rc, Rc[0]]), np.diff(np.r_[zc, zc[0]]))
A0 = (ok.ev(Wb, Rc, zc) * np.sqrt(ds)).T
tt = np.linspace(0, 1, 9)[1:-1]
H = np.concatenate([ok.ev(Ub, Rc, zc)] + [ok.ev(Ub, 1 + f*(Rc-1), f*zc) for f in tt], axis=1).T
Q, Rr = np.linalg.qr(H); Ri = np.linalg.inv(Rr)
_, s, Vt = np.linalg.svd(A0 @ Ri, full_matrices=False)
v1, v2 = Ri @ Vt[-1], Ri @ Vt[-2]
xg = np.linspace(0.6, 1.4, 321); RR, ZZ = np.meshgrid(xg, xg - 1.0)
G = ok.ev(Wb, RR, ZZ)
crv = np.stack([Rc, zc], 1)
for shrink in (0.94, 0.85):
    poly = np.stack([1 + shrink*(Rc-1), shrink*zc], 1)
    inside = Path(poly).contains_points(np.stack([RR.ravel(), ZZ.ravel()], 1)).reshape(RR.shape)
    for al in np.linspace(0, np.pi, 90, endpoint=False):
        coef = np.cos(al)*v1 + np.sin(al)*v2
        F = np.tensordot(coef, G, axes=([0],[0]))
        for L in ok.closed_loops(xg, xg-1.0, F, inside):
            dmin = min(np.min(np.hypot(*(crv - p).T)) for p in L)
            diam = np.max(np.hypot(*(L[:,None,:]-L[None,:,:]).transpose(2,0,1)))
            Wrms = np.sqrt(np.mean(np.tensordot(coef, ok.ev(Wb, Rc, zc), axes=([0],[0]))**2)) / np.sqrt(np.mean(F[inside]**2))
            print(f"shrink {shrink}: alpha {al:.3f}: loop diameter {diam:.4f}, distance to outer curve {dmin:.4f}, rel. rms of W on outer curve {Wrms:.1e}", flush=True)
print("done")
