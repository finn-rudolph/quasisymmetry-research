"""obj (min over fiber of |level-11 eqs|) of given points evaluated in several rho normalisations, plus the
normalised residual obj / |level-11 eqs at Z = 0, fiber as is| (scale check).
usage: objrho.py free C0 Xe0 N,rho,file1.npy [N,rho,file2.npy ...]  (each file: stage-N layout at rho, fixed slice)"""
import sys, numpy as np
from m15lib import mk, load_vec, rescale, Stage, Blocks, structure
free, C0, Xe0 = sys.argv[1] == '1', float(sys.argv[2]), float(sys.argv[3])
specs = [a.split(',') for a in sys.argv[4:]]
for rho in (0.3, 0.5, 0.7, 1.0):
    S = mk(11, rho, free=free, C0=C0, Xe0=Xe0); S.chunk = 64
    St = Stage(S); Bk = Blocks(St)
    out = []
    for sp in specs:
        N0, r0, f = sp[:3]
        y = rescale(mk(int(N0), float(r0), free=len(sp) > 3, C0=C0, Xe0=Xe0), load_vec(f), S)
        D = structure(Bk, y, base_dim=8 if free else 6)
        out.append(f"{D['obj']:.4e} (M10 gap {D['gaps']['m10'][1]:.1f}, Af gap {D['gaps']['f'][1]:.1f})")
    print(f"rho={rho}: " + " | ".join(out), flush=True)
