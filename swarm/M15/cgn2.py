"""Constrained minimisation of the stage-11 objective on pi_6(Z_10) with a structured quasi-Newton model (large-residual
problem): model Hessian H = G + S in base coordinates (G = Abt^T Abt, Gauss-Newton; S = PSB secant estimate of the
residual-curvature term, transported between points by the overlap of the base bases), trust region on the 6-jet
change.  One fresh structure per trial (correct_fresh), no separate fiber step (base_step optimises the fiber).
obj = min over fiber (high levels in null M10, level-11 unknowns) of |level-11 equations| (exact at fixed 6-jet).
usage: cgn2.py start.npy Nstart rho_start tag [rho=0.5] [free=0] [its=40] [tr=0.2] [freein=0] [C0=.7] [Xe0=1]"""
import sys, os, time, numpy as np, jax.numpy as jnp
from m15lib import mk, load_vec, rescale, Stage, Blocks, structure, correct_fresh, base_step, coef_by_deg
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
f0, N0, rho0, tag = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
kw = dict(a.split('=') for a in sys.argv[5:] if '=' in a)
rho, free, its, tr = float(kw.get('rho', 0.5)), kw.get('free', '0') == '1', int(kw.get('its', 40)), float(kw.get('tr', 0.2))
qn = kw.get('qn', '1') == '1'      # 0: pure Gauss-Newton (S = 0)
nb = 8 if free else 6
C0, Xe0 = float(kw.get('C0', 0.7)), float(kw.get('Xe0', 1.0))
So = mk(N0, rho0, free=kw.get('freein', '0') == '1', C0=C0, Xe0=Xe0)
S = mk(11, rho, free=free, C0=C0, Xe0=Xe0); S.chunk = 64
y = rescale(So, load_vec(f0), S)
St = Stage(S); Bk = Blocks(St)
t0 = time.time()
y0 = y.copy()
y, nc, D = correct_fresh(Bk, base_step(Bk, y, structure(Bk, y, base_dim=nb), np.zeros(nb)), nb)


def data(y, D):
    d = S.parts(jnp.asarray(y))
    return (f"beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} C0={float(d['C'][0]):+.3f} "
            f"|u0|={np.linalg.norm([float(d['Xq'][2][k][0]) for k in range(3)]):.3f}")


def tr_solve(H, g, B6, tr):
    """min g.b + b.H.b/2 subject to |B6 b| <= tr (B6 orthonormal columns: |B6 b| = |b|)."""
    w, V = np.linalg.eigh(H)
    gt = V.T @ g
    lo = max(0.0, -w.min() + 1e-14 * max(1.0, abs(w).max()))
    step = lambda lam: -V @ (gt / (w + lam))
    if w.min() > 0 and np.linalg.norm(step(0.0)) <= tr:
        return step(0.0)
    a, b = lo, lo + 1.0
    while np.linalg.norm(step(b)) > tr:
        b *= 4
    for _ in range(80):
        m = 0.5 * (a + b)
        if np.linalg.norm(step(m)) > tr:
            a = m
        else:
            b = m
    return step(b)


Smat = np.zeros((nb, nb))
print(f"[{tag}] start rho={rho} free={free} obj={D['obj']:.6e} |c|={nc:.1e} {data(y, D)}", flush=True)
for it in range(its):
    A, bt = D['Abt'], D['bt']
    G = A.T @ A
    g = A.T @ bt
    H = G + Smat
    ok = False
    for _ in range(4):
        beta = tr_solve(H, g, D['B6'], tr)
        pred = 0.5 * np.linalg.norm(bt) ** 2 - (0.5 * np.linalg.norm(bt) ** 2 + g @ beta + 0.5 * beta @ H @ beta)
        yt, nct, Dt = correct_fresh(Bk, base_step(Bk, y, D, beta), nb)
        act = 0.5 * D['obj'] ** 2 - 0.5 * Dt['obj'] ** 2
        rat = act / pred if pred > 0 else -1
        if nct < 1e-9 and act > 0:
            ok = True
            break
        tr /= 2
        Smat[:] = 0.0                  # rejected: drop the secant term (it is built from noisy gradient differences)
        H = G.copy()
    ua_, sa_, _ = np.linalg.svd(A, full_matrices=False)
    floor = np.linalg.norm(bt - ua_ @ (ua_.T @ bt))
    print(f"[{tag}] it {it}: obj={D['obj']:.6e} -> {Dt['obj']:.6e} floor={floor:.2e} ok={ok} ratio={rat:.2f} |step|={np.linalg.norm(beta):.2e} tr={tr:.1e} "
          f"|grad|={np.linalg.norm(g):.2e} eigH={np.linalg.eigvalsh(H).min():.1e}..{np.linalg.eigvalsh(H).max():.1e} "
          f"|S|={np.linalg.norm(Smat):.1e} |y6-y6_0|={np.linalg.norm((yt if ok else y)[Bk.cL]-y0[Bk.cL]):.2e} "
          f"s46={Dt['gaps']['cond'][2]:.1e} {data(yt if ok else y, Dt if ok else D)} t={time.time()-t0:.0f}s", flush=True)
    if not ok:
        if tr < 1e-7:
            break
        continue
    # transport to the new base and structured secant (PSB) update of S
    P = Dt['B6'].T @ D['B6']
    s = P @ beta
    gn = Dt['Abt'].T @ Dt['bt']
    Gn = Dt['Abt'].T @ Dt['Abt']
    Sm = P @ Smat @ P.T
    ysh = gn - P @ g - Gn @ s
    r = ysh - Sm @ s
    ss = s @ s
    if qn and np.linalg.norm(s) > 1e-4 and rat > 0.1:
        Smat = Sm + (np.outer(r, s) + np.outer(s, r)) / ss - (s @ r) * np.outer(s, s) / ss ** 2
        Smat = 0.5 * (Smat + Smat.T)
        nG, nS = np.linalg.norm(Gn, 2), np.linalg.norm(Smat, 2)
        if nS > nG:                    # keep the Gauss-Newton part dominant
            Smat *= nG / nS
    else:
        Smat = np.zeros_like(Smat) if not qn else Sm
    y, D = yt, Dt
    if rat > 0.5 and np.linalg.norm(beta) > 0.7 * tr:
        tr *= 2
    elif rat < 0.2:
        tr /= 2
    np.save(os.path.join(OUT, f'cgn2_{tag}.npy'), y)
print(f"[{tag}] end: obj={D['obj']:.6e} |grad|={np.linalg.norm(D['Abt'].T @ D['bt']):.2e} s46={D['gaps']['cond'][2]:.1e}; coef max by degree " +
      " ".join(f"{x:.1e}" for x in coef_by_deg(S, y)), flush=True)
