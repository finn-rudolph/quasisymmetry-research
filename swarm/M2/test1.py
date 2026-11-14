"""Round 1: affine structure of the high levels and the exact extension test at L5's N=7 solution (e-chart).
Usage: test1.py file.npy N0 [gauge] [es=..]"""
import sys, time, numpy as np, jax.numpy as jnp
from m2lib import Chart, Elim, coker_split

f, N0 = sys.argv[1], int(sys.argv[2])
gauge = 's' if 'gs' in sys.argv else 'e'
fes = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
kw = dict(fix_Xe=1.0, fix_C=0.7, gauge=gauge, fix_es=fes)
So = Chart(N0, **kw)
z = np.load(f)
print(f"N0={N0}: |F| = {np.linalg.norm(np.asarray(So.F(jnp.asarray(z)))):.2e}", flush=True)
rng = np.random.default_rng(0)
for N, K0 in [(N0, 4), (N0 + 1, 4), (N0 + 1, 5)]:
    t0 = time.time()
    S = Chart(N, **kw)
    y = S.pad_from(So, z) if N > N0 else z
    E = Elim(S, K0)
    yL, w0 = E.split(y)
    aff = E.check_affine(yL, rng)
    FL = np.asarray(E.FL(jnp.asarray(yL)))
    M, h = E.Mh(yL)
    r, sv, c, w, U = coker_split(M, h)
    print(f"N={N} K0={K0}: nL={E.nL} nH={E.nH} eqL={len(E.eL)} eqH={len(E.eH)} affine-defect={aff:.1e} "
          f"|F_low|={np.linalg.norm(FL):.1e} rank M={r} coker={M.shape[0]-r} gap={sv[r-1]:.1e}/{(sv[r] if r < len(sv) else 0):.1e} "
          f"|h|={np.linalg.norm(h):.1e} |c|={np.linalg.norm(c):.2e} t={time.time()-t0:.0f}s", flush=True)
    cs = np.sort(np.abs(c))[::-1]
    print("   |c| sorted (top 30): " + " ".join(f"{v:.1e}" for v in cs[:30]), flush=True)
