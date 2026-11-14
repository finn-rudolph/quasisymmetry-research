"""Symbol (top block) ranks at a point whose 1-jet satisfies the degree-0 equations (padded N=3 solution).
Usage: symbol_at_sol.py file.npy fixXe fixC [ray] [noR2]"""
import sys, numpy as np, jax.numpy as jnp
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
from obstruction import stage_rows
f = sys.argv[1]; fx = float(sys.argv[2]); fc = float(sys.argv[3])
ex = ('ray',) if 'ray' in sys.argv else ()
So = Chart(3, fix_Xe=fx, fix_C=fc, extra=ex)
z = np.load(f)
for N in range(3, 9):
    for e2 in [ex, ()] if ex else [()]:
        S = Chart(N, fix_Xe=fx, fix_C=fc, extra=e2)
        y = S.pad_from(So, z) if N > 3 else z
        J = np.asarray(S.Jf(jnp.asarray(y)))
        rows = stage_rows(S); cols = np.where(S.degy == N)[0]
        sv = np.linalg.svd(J[np.ix_(rows, cols)], compute_uv=False)
        r = int(np.sum(sv > 1e-10 * sv[0]))
        nid = int(np.sum(S.A.deg == N - 3))
        print(f"N={N} extra={e2}: new unk {len(cols)}, new eqs {len(rows)}, rank {r}, kernel {len(cols)-r}, cokernel {len(rows)-r}, "
              f"(closure ids {nid}); gap sv[r-1]/sv[r] = {sv[r-1]:.1e}/{(sv[r] if r < len(sv) else 0):.1e}", flush=True)
