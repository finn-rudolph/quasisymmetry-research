"""Float rank of the stage-N elimination matrix M (K0 = 6) at the 6-jet of a stage-N0 solution: singular values around
the generic rank (exact mod p: N=9: 377, N=10: 573, N=11: 806).  usage: dropcheck.py N file1:N0 [file2:N0 ...] (rho = 1 layouts)"""
import sys, numpy as np, jax.numpy as jnp
from m15lib import mk, load_vec, rescale
from m2lib import Elim
GEN = {9: 377, 10: 573, 11: 806, 12: 1078}
N = int(sys.argv[1])
S = mk(N, 1.0); S.chunk = 32
E = Elim(S, 6, noid=True)
E.chunk = 32
for spec in sys.argv[2:]:
    f, N0 = spec.split(':')
    y = rescale(mk(int(N0), 1.0), load_vec(f), S)
    yL, _ = E.split(y)
    M, h = E.Mh(yL)
    sv = np.linalg.svd(M, compute_uv=False)
    g = GEN[N]
    print(f"N={N} at {f.split('/')[-1]} (stage {N0}): M {M.shape}; sv/sv0 at ranks {g-2}..{g+1}: " +
          " ".join(f"{sv[k-1]/sv[0]:.1e}" for k in range(g - 2, g + 2)), flush=True)
