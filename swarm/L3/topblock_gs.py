"""dim ker Q_N for N = Nmin..Nmax at a random GS jet (as in gs_scan.py) with one parameter set.
usage: P1_PRIME=101 topblock_gs.py Nmin Nmax SEED slot idx value
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gs_seed import gs_seed, P
from rigid_rank import load_lin, build_matrix, rref_mod_p
from topblock import top_block
Nmin, Nmax, sd, slot, idx, val = (int(x) for x in sys.argv[1:7])
lin_fun, keys = load_lin()
rng = np.random.default_rng(sd); r = lambda: int(rng.integers(1, P))
base = [r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r()], [r(), r()], r()]
if isinstance(base[slot], list): base[slot][idx] = val
else: base[slot] = val
bg = gs_seed(Nmax + 4, *base)
out = []
for N in range(Nmin, Nmax + 1):
    M, cols = build_matrix(bg, N, lin_fun, keys)
    Q = top_block(M, N, cols)
    rk, _, _ = rref_mod_p(Q.copy())
    out.append(Q.shape[1] - rk)
print(f'value {val}: dim ker Q_N for N={Nmin}..{Nmax}: {out}')
