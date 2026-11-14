"""Trust-region Newton for phi = obj^2/2 on pi_6(Z_10) (base coordinates): gradient g = Abt^T bt (exact by the envelope
theorem at fiber-optimal points), Hessian by central differences of g along the k6 base directions (each perturbed point
corrected back to Z_10 and fiber-optimised; gradients transported by the overlap of the base bases), symmetrised.
Accept on decrease of obj; logs obj, GN floor, Hessian spectrum (and the GN part), step, 1-jet data.
usage: newton.py start.npy Nstart rho_start tag [rho=0.3] [free=1] [freein=1] [its=10] [tr=0.1] [h=2e-3] [C0=.7] [Xe0=1]"""
import sys, os, time, numpy as np, jax.numpy as jnp
from m15lib import mk, load_vec, rescale, Stage, Blocks, structure, correct_fresh, base_step, coef_by_deg
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
f0, N0, rho0, tag = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
kw = dict(a.split('=') for a in sys.argv[5:] if '=' in a)
rho, free, its, tr, h = float(kw.get('rho', 0.3)), kw.get('free', '1') == '1', int(kw.get('its', 10)), float(kw.get('tr', 0.1)), float(kw.get('h', 2e-3))
C0, Xe0 = float(kw.get('C0', 0.7)), float(kw.get('Xe0', 1.0))
nb = 8 if free else 6
So = mk(N0, rho0, free=kw.get('freein', '1') == '1', C0=C0, Xe0=Xe0)
S = mk(11, rho, free=free, C0=C0, Xe0=Xe0); S.chunk = 64
y = rescale(So, load_vec(f0), S)
St = Stage(S); Bk = Blocks(St)
t0 = time.time()
y, nc, D = correct_fresh(Bk, base_step(Bk, y, structure(Bk, y, base_dim=nb), np.zeros(nb)), nb)


def data(y):
    d = S.parts(jnp.asarray(y))
    return (f"beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} C0={float(d['C'][0]):+.3f} "
            f"|u0|={np.linalg.norm([float(d['Xq'][2][k][0]) for k in range(3)]):.3f}")


def grad_at(D):
    return D['Abt'].T @ D['bt']


print(f"[{tag}] start rho={rho} free={free} obj={D['obj']:.6e} |c|={nc:.1e} {data(y)}", flush=True)
for it in range(its):
    g0 = grad_at(D)
    G = D['Abt'].T @ D['Abt']
    H = np.zeros((nb, nb))
    for i in range(nb):
        e = np.zeros(nb); e[i] = h
        cols = []
        for sgn in (1, -1):
            yp, ncp, Dp = correct_fresh(Bk, base_step(Bk, y, D, sgn * e), nb)
            P = D['B6'].T @ Dp['B6']             # new-base coordinates -> old-base coordinates
            cols.append(P @ grad_at(Dp))
        H[:, i] = (cols[0] - cols[1]) / (2 * h)
    H = 0.5 * (H + H.T)
    w, V = np.linalg.eigh(H)
    wg = np.linalg.eigvalsh(G)
    gt = V.T @ g0
    step = lambda lam: -V @ (gt / (w + lam))
    lo = max(0.0, -w.min() * (1 + 1e-9) + 1e-30)
    ua_, sa_, _ = np.linalg.svd(D['Abt'], full_matrices=False)
    floor = np.linalg.norm(D['bt'] - ua_ @ (ua_.T @ D['bt']))
    ok = False
    for _ in range(6):
        if w.min() > 0 and np.linalg.norm(step(0.0)) <= tr:
            beta = step(0.0)
        else:
            a, b = lo, lo + abs(w).max() + 1e-30
            while np.linalg.norm(step(b)) > tr:
                b *= 4
            for _ in range(100):
                m = 0.5 * (a + b)
                a, b = (m, b) if np.linalg.norm(step(m)) > tr else (a, m)
            beta = step(b)
        pred = -(g0 @ beta + 0.5 * beta @ H @ beta)
        yt, nct, Dt = correct_fresh(Bk, base_step(Bk, y, D, beta), nb)
        act = 0.5 * D['obj'] ** 2 - 0.5 * Dt['obj'] ** 2
        rat = act / pred if pred > 0 else -1.0
        if nct < 1e-9 and act > 0:
            ok = True
            break
        tr /= 2
    print(f"[{tag}] it {it}: obj={D['obj']:.6e} -> {Dt['obj']:.6e} floor={floor:.2e} ok={ok} ratio={rat:.2f} |step|={np.linalg.norm(beta):.2e} "
          f"tr={tr:.1e} |g|={np.linalg.norm(g0):.1e} eigH={w.min():.1e}..{w.max():.1e} eigGN={wg.min():.1e}..{wg.max():.1e} "
          f"s46={(Dt if ok else D)['gaps']['cond'][2]:.1e} {data(yt if ok else y)} t={time.time()-t0:.0f}s", flush=True)
    if ok:
        y, D = yt, Dt
        if rat > 0.5 and np.linalg.norm(beta) > 0.7 * tr:
            tr *= 2
        elif rat < 0.2:
            tr /= 2
        np.save(os.path.join(OUT, f'nt_{tag}.npy'), y)
    elif tr < 1e-6:
        break
print(f"[{tag}] end: obj={D['obj']:.6e} coef max by degree " + " ".join(f"{x:.1e}" for x in coef_by_deg(S, y)), flush=True)
