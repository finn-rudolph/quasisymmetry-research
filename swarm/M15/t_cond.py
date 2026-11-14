"""Conditioning of the stage-10 constraint Jacobian vs rho and equilibration (M2's stage-10 point)."""
import sys, numpy as np
from m15lib import mk, load_vec, rescale, Stage, top_split
z = load_vec('swarm/M2/fh_fs10_N10_mp.npy')
S10_1 = mk(10, 1.0)
for rho in (1.0, 0.5, 0.35):
    S10 = mk(10, rho); S10.chunk = 64
    y = rescale(S10_1, z, S10)
    St = Stage(S10)
    J = St.J(y)
    s = np.linalg.svd(J, compute_uv=False)
    rn = np.linalg.norm(J, axis=1); Jr = J / rn[:, None]
    s2 = np.linalg.svd(Jr, compute_uv=False)
    cn = np.linalg.norm(Jr, axis=0); cn[cn == 0] = 1; Jrc = Jr / cn[None, :]
    s3 = np.linalg.svd(Jrc, compute_uv=False)
    print(f"rho={rho}: raw {s[0]:.1e}..{s[-1]:.1e} ({s[-1]/s[0]:.1e}); row-eq ({s2[-1]/s2[0]:.1e}); row+col-eq ({s3[-1]/s3[0]:.1e}); "
          f"smallest 6 (row+col, rel): " + " ".join(f"{x/s3[0]:.1e}" for x in s3[-6:]), flush=True)
