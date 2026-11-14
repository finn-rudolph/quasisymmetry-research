import numpy as np
from m15lib import mk, load_vec, rescale, Stage, Blocks
for rho in (1.0, 0.5):
    S = mk(11, rho); S.chunk = 64
    y = rescale(mk(10, 1.0), load_vec('swarm/M2/fh_fs10_N10_mp.npy'), S)
    St = Stage(S); Bk = Blocks(St)
    J = St.J(y)
    print(f"rho={rho}: cL {len(Bk.cL)} cH {len(Bk.cH)} cZ {len(Bk.cZ)} rlo {len(Bk.rlo)} rhi {len(Bk.rhi)} rnew {len(Bk.rnew)}")
    s = np.linalg.svd(J[np.ix_(Bk.rlo, Bk.cL)], compute_uv=False)
    print("  Jlo sv last 4 rel:", " ".join(f"{x/s[0]:.1e}" for x in s[-4:]), "count", len(s))
    s1 = np.linalg.svd(J[np.ix_(Bk.rhi, Bk.cH)], compute_uv=False)
    print("  M10 sv rel 566..580:", " ".join(f"{x/s1[0]:.1e}" for x in s1[565:580]), "count", len(s1))
