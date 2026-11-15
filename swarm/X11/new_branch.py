"""New s-gauge branch (fixed slice C0, |u0| = Xe0, e_s(0) = 1): random N=4 start (LM, seed), gauge fix (sfix), then
stage-by-stage homotopy F(y) = (1-tau) F(y0) on the identity-free system in rho-scaled coordinates (as
swarm/M9/branch_rho.py, min-norm Gauss-Newton corrector, relative tolerance) up to Nmax.
usage: branch15.py tag seed C0 Xe0 Nmax rho [start=file.npy N0=..]  -> runs/br15_<tag>_N<N>.npy (rho layout, also rho=1)"""
import sys, os, time, gc, jax, numpy as np, jax.numpy as jnp
sys.path.insert(0,"swarm/M15")
from scipy.optimize import least_squares
from m15lib import mk, rescale, Stage, coef_by_deg
from m2lib import s_gauge_fix, stage_conditions, proj_res
from chart_jets import Chart
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
tag, seed, C0, Xe0, Nmax, rho = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
kw = dict(a.split('=') for a in sys.argv[7:] if '=' in a)
t0 = time.time()
if 'start' in kw:
    N0 = int(kw['N0'])
    So = mk(N0, float(kw.get('rho0', 1.0)), C0=C0, Xe0=Xe0)
    y = rescale(So, np.load(kw['start']), mk(N0, rho, C0=C0, Xe0=Xe0))
else:
    N0 = 4
    S0 = Chart(4, gauge='s', fix_Xe=Xe0, fix_C=C0, fix_es=1.0)
    rng = np.random.default_rng(5000 + seed)
    y0 = S0.random_start(rng, scale=0.3 + 0.1 * (seed % 4))
    r = least_squares(lambda v: np.asarray(S0.F(jnp.asarray(v))), y0, jac=lambda v: np.asarray(S0.Jf(jnp.asarray(v))),
                      method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=800)
    if np.linalg.norm(r.fun) > 1e-11:
        print(f"[{tag}] N=4 LM failed |F|={np.linalg.norm(r.fun):.1e}", flush=True)
        sys.exit(1)
    Sf = mk(4, 1.0, C0=C0, Xe0=Xe0)
    yf, rz = s_gauge_fix(S0, r.x, Sf)
    d = S0.parts(jnp.asarray(r.x))
    print(f"[{tag}] N=4: |F|={np.linalg.norm(r.fun):.1e} beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} gauge resid {rz:.1e}", flush=True)
    y = rescale(Sf, yf, mk(4, rho, C0=C0, Xe0=Xe0))
So = mk(N0, rho, C0=C0, Xe0=Xe0)
print(f"[{tag}] start N0={N0} rho={rho}: |F|={np.linalg.norm(np.asarray(So.F(jnp.asarray(y)))):.2e}", flush=True)
for N in range(N0 + 1, Nmax + 1):
    t1 = time.time()
    S = mk(N, rho, C0=C0, Xe0=Xe0); S.chunk = 64
    y = rescale(So, y, S)
    if N >= 6:
        c = stage_conditions(S, y, (N + 1) // 2, noid=True)
        E = c['E']; yL, _ = E.split(y)
        _, w, _, _ = proj_res(E, yL, c['rankM'])
        y = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
    St = Stage(S)
    r0 = St.F(y); n0 = np.linalg.norm(r0)
    tol = max(1e-13, 1e-7 * n0)

    def correct(v, target, its=6):
        sv, rk = np.array([np.nan]), 1
        for _ in range(its):
            res = St.F(v) - target
            if np.linalg.norm(res) < 1e-3 * tol:
                break
            U, sv, Vt = np.linalg.svd(St.J(v), full_matrices=False)
            rk = int(np.sum(sv > 1e-15 * sv[0]))
            v = v - Vt[:rk].T @ ((U[:, :rk].T @ res) / sv[:rk])
        return v, np.linalg.norm(St.F(v) - target), sv[rk - 1] / sv[0]
    tau, dt, nacc, ntrial = 0.0, 0.25, 0, 0
    while tau < 1.0 and dt > 1e-5 and time.time()-t1<300:
        ntrial += 1
        tn = min(1.0, tau + dt)
        v, nr, smin = correct(y, (1 - tn) * r0)
        if nr < tol:
            tau, y, dt, nacc = tn, v, dt * 1.5, nacc + 1
        else:
            dt /= 3
        if ntrial%5==0:
            print(f'[{tag}] N={N} trial={ntrial} tau={tau:.6f} dt={dt:.2e} c={nr:.2e}',flush=True)
            np.savetxt(os.path.join(OUT,f'br15_{tag}_partial_N{N}.txt'),y,fmt='%.17e')
    v, nr, smin = correct(y, 0 * r0, its=10)
    if nr < np.linalg.norm(St.F(y)):
        y = v
    d = S.parts(jnp.asarray(y))
    print(f"[{tag}] N={N}: tau={tau:.4f} ({nacc} steps) |F|={np.linalg.norm(St.F(y)):.2e} |F(y0)|={n0:.1e} s_min/s_max={smin:.1e} "
          f"beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} coef max by deg: " +
          " ".join(f"{x:.1e}" for x in coef_by_deg(S, y)) + f" t={time.time()-t1:.0f}s", flush=True)
    np.save(os.path.join(OUT, f'br15_{tag}_N{N}.npy'), y)
    np.savetxt(os.path.join(OUT, f'br15_{tag}_N{N}_coefficients.txt'), y, fmt='%.17e')
    if tau < 1.0:
        print(f"[{tag}] homotopy failed at N={N}", flush=True)
        break
    So = S
    jax.clear_caches(); gc.collect()
print(f"[{tag}] done t={time.time()-t0:.0f}s", flush=True)
