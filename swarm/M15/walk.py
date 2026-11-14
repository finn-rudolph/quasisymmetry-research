"""Random walk on pi_6(Z_10) (stage 10 kept exact): steps of length h (6-jet norm) along a fixed random direction of
T pi_6(Z_10) (re-projected each step), Newton correction with fresh Jacobians, exact fiber optimisation; logs
obj = min over fiber of |level-11 eqs| and the 1-jet data along the path; saves the endpoint.
usage: walk.py start.npy Nstart rho_start tag [rho=0.5] [free=0] [h=0.1] [steps=20] [seed=0] [C0=.7] [Xe0=1] [dir=rand|flat] [sign=+|-]"""
import sys, os, time, numpy as np, jax.numpy as jnp
from m15lib import mk, load_vec, rescale, Stage, Blocks, structure, correct_fresh, base_step, coef_by_deg
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
f0, N0, rho0, tag = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
kw = dict(a.split('=') for a in sys.argv[5:] if '=' in a)
rho, free, h, steps = float(kw.get('rho', 0.5)), kw.get('free', '0') == '1', float(kw.get('h', 0.1)), int(kw.get('steps', 20))
C0, Xe0 = float(kw.get('C0', 0.7)), float(kw.get('Xe0', 1.0))
nb = 8 if free else 6
So = mk(N0, rho0, free=kw.get('freein', '0') == '1', C0=C0, Xe0=Xe0)
S = mk(11, rho, free=free, C0=C0, Xe0=Xe0); S.chunk = 64
y = rescale(So, load_vec(f0), S)
St = Stage(S); Bk = Blocks(St)
rng = np.random.default_rng(int(kw.get('seed', 0)))
t0 = time.time()
D = structure(Bk, y, base_dim=nb)
y, nc, D = correct_fresh(Bk, base_step(Bk, y, D, np.zeros(nb)), nb)
if kw.get('dir', 'rand') == 'flat':          # softest direction of the Gauss-Newton Hessian of the stage-11 conditions
    w, V = np.linalg.eigh(D['Abt'].T @ D['Abt'])
    dirL = D['B6'] @ V[:, 0] * (1 if kw.get('sign', '+') == '+' else -1)
else:
    dirL = D['B6'] @ rng.normal(size=nb)
dirL /= np.linalg.norm(dirL)


def info(y, D):
    d = S.parts(jnp.asarray(y))
    return (f"beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} C0={float(d['C'][0]):+.3f} "
            f"|u0|={np.linalg.norm([float(d['Xq'][2][k][0]) for k in range(3)]):.3f} s46={D['gaps']['cond'][2]:.1e} "
            f"coef<=6 {np.max(np.abs(y[Bk.cL])):.1e} hi {np.max(np.abs(y[Bk.cH])):.1e}")


print(f"[{tag}] start obj={D['obj']:.5e} |c|={nc:.1e} {info(y, D)}", flush=True)
for k in range(steps):
    # project the walking direction on the current base and step
    beta = np.linalg.lstsq(D['B6'], dirL, rcond=None)[0]
    beta *= h / max(np.linalg.norm(D['B6'] @ beta), 1e-300)
    ok = False
    for _ in range(5):
        yt, nc, Dt = correct_fresh(Bk, base_step(Bk, y, D, beta), nb)
        if nc < 1e-9:
            yt, nc, Dt = correct_fresh(Bk, base_step(Bk, yt, Dt, np.zeros(nb)), nb)    # fiber optimisation
        if nc < 1e-9:
            ok = True
            break
        beta /= 2
    if not ok:
        print(f"[{tag}] step {k}: correction failed (|c|={nc:.1e}); stop", flush=True)
        break
    dirL = Dt['B6'] @ np.linalg.lstsq(Dt['B6'], yt[Bk.cL] - y[Bk.cL], rcond=None)[0]
    dirL /= np.linalg.norm(dirL)
    y, D = yt, Dt
    print(f"[{tag}] step {k}: |step6|={np.linalg.norm(D['B6'] @ beta):.2e} obj={D['obj']:.5e} |c|={nc:.1e} {info(y, D)} t={time.time()-t0:.0f}s", flush=True)
    np.save(os.path.join(OUT, f'walk_{tag}.npy'), y)
