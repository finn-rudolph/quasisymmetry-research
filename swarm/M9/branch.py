"""New branch of s-gauge chart jets (fixed slice C0=.7, |u0|=1, e_s(0)=1): from an L5 N0 solution (Chart layout, not
gauge-fixed) -> M2's sfix layout -> chained homotopies F(y) = (1 - tau) F(y0) (identity-free system, exact Jacobian,
min-norm Gauss-Newton corrector, as swarm/M2/fullhom.py) for N = N0+1 .. Nmax; saves runs/br_<tag>_N<N>.npy.
usage: branch.py start.npy N0 Nmax tag"""
import sys, os, time, numpy as np, jax.numpy as jnp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
from m2lib import make_chart, transfer, closure_drop, stage_conditions, proj_res, s_gauge_fix
from chart_jets import Chart
f, N0, Nmax, tag = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
OUT = os.path.join(HERE, 'runs')
S0 = Chart(N0, gauge='s', fix_Xe=1.0, fix_C=0.7, fix_es=1.0)
Sf = make_chart(N0, gauge='s', sfix=True, es=1.0)
y, rz = s_gauge_fix(S0, np.load(f), Sf)
print(f"[{tag}] N0={N0}: gauge-fixed (resid {rz:.1e}), |F|={np.linalg.norm(np.asarray(Sf.F(jnp.asarray(y)))):.2e}", flush=True)
So = Sf
for N in range(N0 + 1, Nmax + 1):
    t0 = time.time()
    S = make_chart(N, gauge='s', sfix=True, es=1.0)
    S.chunk = 32
    y = transfer(So, y, S)
    if N >= 6:
        K0 = (N + 1) // 2
        c = stage_conditions(S, y, K0, noid=True)
        E = c['E']; yL, _ = E.split(y)
        _, w, _, _ = proj_res(E, yL, c['rankM'])
        y = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
    keep = np.ones(len(np.asarray(S.F(jnp.asarray(y)))), bool); keep[closure_drop(S)] = False
    Fr = lambda v: np.asarray(S.F(jnp.asarray(v)))[keep]
    Jr = lambda v: np.asarray(S.Jf(jnp.asarray(v)))[keep]
    r0 = Fr(y)

    def correct(v, target, its=6):
        sv, r = np.array([np.nan]), 1
        for _ in range(its):
            res = Fr(v) - target
            if np.linalg.norm(res) < 1e-12:
                break
            U, sv, Vt = np.linalg.svd(Jr(v), full_matrices=False)
            r = int(np.sum(sv > 1e-15 * sv[0]))
            v = v - Vt[:r].T @ ((U[:, :r].T @ res) / sv[:r])
        return v, np.linalg.norm(Fr(v) - target), sv[r - 1]
    tau, dt = 0.0, 0.25
    while tau < 1.0 and dt > 1e-5:
        tn = min(1.0, tau + dt)
        v, nr, smin = correct(y, (1 - tn) * r0)
        if nr < 1e-9 * max(1.0, np.linalg.norm(r0)):
            tau, y, dt = tn, v, dt * 1.5
        else:
            dt /= 3
    Fn = np.linalg.norm(np.asarray(S.F(jnp.asarray(y))))
    d = S.parts(jnp.asarray(y))
    print(f"[{tag}] N={N}: tau={tau:.4f} |F|={Fn:.2e} |F(y0)|={np.linalg.norm(r0):.1e} s_min={smin:.1e} beta0={float(d['beta'][0]):+.3f} "
          f"D0={float(d['D'][0]):+.3f} coef max by degree: " + " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)) +
          f" t={time.time()-t0:.0f}s", flush=True)
    np.save(os.path.join(OUT, f'br_{tag}_N{N}.npy'), y)
    if tau < 1.0:
        print(f"[{tag}] homotopy failed at N={N}", flush=True)
        break
    So = S
