"""Variable projection for the stage-N chart system: the high levels (> K0) are eliminated exactly (linear least
squares, N <= 2 K0); LM runs over the low jet yL only.  Residual r(yL) = [F_low(yL); (I - M M^+) h(yL)].
Usage: varpro.py N K0 start.npy N_start tag gauge(e|s) [free] [sfix] [es=..] [fev=..] [startfree] [startnosfix]
  free: C0 and |X_e(0)| (resp. |X_s(0)|) are unknowns (L5 fixed them).  start*: layout of the start file.
Saves swarm/M2/vplast_<tag>_N<N>.npy (full stage-N unknown vector, layout of the target chart)."""
import sys, time, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
from m2lib import make_chart, transfer, Elim

N, K0, f, N0, tag, g = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
fev = next((int(a[4:]) for a in sys.argv if a.startswith('fev=')), 300)
C0 = next((float(a[3:]) for a in sys.argv if a.startswith('C0=')), 0.7)
So = make_chart(N0, gauge=g, free='startfree' in sys.argv or free, sfix=sfix and 'startnosfix' not in sys.argv, es=es,
                C0=C0)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es, C0=C0)
y = transfer(So, np.load(f), S)
E = Elim(S, K0)
yL0, _ = E.split(y)
st = {}
RANK = [None]


def fun(yL):
    FL = np.asarray(E.FL(jnp.asarray(yL)))
    M, h = E.Mh(yL)
    U, sv, Vt = np.linalg.svd(M, full_matrices=False)
    r = RANK[0] if RANK[0] is not None else int(np.sum(sv > 1e-10 * sv[0]))
    w = -Vt[:r].T @ ((U[:, :r].T @ h) / sv[:r])
    rH = M @ w + h
    st.update(yL=np.array(yL), w=w, Ur=U[:, :r], r=r, sv=sv)
    return np.concatenate([FL, rH])


def jac(yL):
    if st.get('yL') is None or np.any(st['yL'] != yL):
        fun(yL)
    J = E.JL(yL, st['w'])
    JLo, JH = J[E.eL], J[E.eH]
    Ur = st['Ur']
    return np.vstack([JLo, JH - Ur @ (Ur.T @ JH)])


t0 = time.time()
r0 = fun(yL0)
RANK[0] = st['r']
print(f"[{tag}] N={N} K0={K0} gauge={g} free={free} sfix={sfix}: nL={E.nL} nH={E.nH} start |r|={np.linalg.norm(r0):.2e} "
      f"rank M={st['r']} sv[r-1]={st['sv'][st['r']-1]:.1e} sv[r]={st['sv'][st['r']] if st['r'] < len(st['sv']) else 0:.1e}", flush=True)
res = least_squares(fun, yL0, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=fev, x_scale='jac')
rr = fun(res.x)
yfull = np.asarray(E.embed(jnp.asarray(res.x), jnp.asarray(st['w'])))
Ffull = np.asarray(S.F(jnp.asarray(yfull)))
d = S.parts(jnp.asarray(yfull))
Xe0 = np.linalg.norm([float(d['Xq'][2][k][0]) for k in range(3)])
print(f"[{tag}] end: |r|={np.linalg.norm(rr):.2e} |F_full|={np.linalg.norm(Ffull):.2e} nfev={res.nfev} status={res.status} "
      f"sv[r-1]={st['sv'][RANK[0]-1]:.1e} C0={float(d['C'][0]):+.4f} |Xe0|={Xe0:.4f} mu0={float(d['mu'][0]):+.4f} "
      f"beta0={float(d['beta'][0]):+.4f} D0={float(d['D'][0]):+.4f} |yL|={np.linalg.norm(res.x):.2e} |w|={np.linalg.norm(st['w']):.2e} "
      f"|dyL|={np.linalg.norm(res.x - yL0):.2e} t={time.time()-t0:.0f}s", flush=True)
print(f"[{tag}] coef max by degree: " + " ".join(f"{np.max(np.abs(yfull[S.degy == k])):.1e}" for k in range(1, N + 1)))
if g == 's':
    ess = np.asarray(S.A.d(S.e_series(d), 2))
    print(f"[{tag}] e_s by degree: " + " ".join(f"{np.max(np.abs(ess[S.A.deg[:len(ess)] == k])):.1e}" for k in range(N - 1)), flush=True)
np.save(f"swarm/M2/vplast_{tag}_N{N}.npy", yfull)
