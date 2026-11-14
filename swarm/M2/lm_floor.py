"""Least-squares floor of the identity-free stage-N system from the padded stage-(N-1) solution (high levels pre-solved
by least squares with the K0-jet fixed): Levenberg-Marquardt with exact Jacobian; prints |F|, |grad|, |y|, low-jet
change.  A positive floor with |grad| -> 0 at bounded |y| = a local minimum > 0 (no solution near this branch).
Usage: lm_floor.py N start.npy N0 K0 tag gauge [free] [sfix] [es=..] [its=..]"""
import sys, time, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer, closure_drop, stage_conditions, proj_res

N, f, N0, K0, tag, g = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
its = next((int(a[4:]) for a in sys.argv if a.startswith('its=')), 60)
So = make_chart(N0, gauge=g, free=free and 'startfixed' not in sys.argv, sfix=sfix, es=es)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
y = transfer(So, np.load(f), S)
c = stage_conditions(S, y, K0, noid=True)
E = c['E']
yL0, _ = E.split(y)
_, w, _, _ = proj_res(E, yL0, c['rankM'])
y = np.asarray(E.embed(jnp.asarray(yL0), jnp.asarray(w)))
keep = np.ones(len(np.asarray(S.F(jnp.asarray(y)))), bool)
keep[closure_drop(S)] = False
Fr = lambda v: np.asarray(S.F(jnp.asarray(v)))[keep]
Jr = lambda v: np.asarray(S.Jf(jnp.asarray(v)))[keep]
F = Fr(y)
lam = 1e-6
t0 = time.time()
print(f"[{tag}] N={N}: eqs {keep.sum()} unknowns {S.ny}; start |F|={np.linalg.norm(F):.3e} (genuine conditions on the {K0}-jet: {c['genuine']})", flush=True)
for it in range(its):
    J = Jr(y)
    gr = J.T @ F
    H = J.T @ J
    dg = np.diag(H) + 1e-30
    while True:
        step = -np.linalg.solve(H + lam * np.diag(dg), gr)
        Fn = Fr(y + step)
        if np.linalg.norm(Fn) < np.linalg.norm(F):
            y, F = y + step, Fn
            lam = max(lam / 3, 1e-14)
            break
        lam *= 5
        if lam > 1e10:
            break
    yL, _ = E.split(y)
    if it % 5 == 0 or lam > 1e10:
        print(f"[{tag}] it {it}: |F|={np.linalg.norm(F):.4e} |grad|={np.linalg.norm(gr):.2e} lam={lam:.1e} |y|={np.linalg.norm(y):.3e} "
              f"|dyL|={np.linalg.norm(yL - yL0):.2e} t={time.time()-t0:.0f}s", flush=True)
    if lam > 1e10:
        break
np.save(f"swarm/M2/lmf_{tag}_N{N}.npy", y)
print(f"[{tag}] end |F|={np.linalg.norm(F):.4e}; coef max by degree: " +
      " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)), flush=True)
