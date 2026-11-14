"""Full-system homotopy F(y) = (1 - tau) F(y0) on the identity-free equation set (closure-redundant R3pb rows
dropped, m2lib.closure_drop), Gauss-Newton corrector with exact Jacobian and min-norm steps, adaptive tau.
y0 = padded lower-stage solution, high levels optionally pre-solved by least squares (lsq0, K0).
Usage: fullhom.py N start.npy N0 tag gauge [free] [sfix] [es=..] [dtau=..] [lsq0=K0]"""
import sys, time, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer, closure_drop, Elim, proj_res, stage_conditions

N, f, N0, tag, g = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
dt = next((float(a[5:]) for a in sys.argv if a.startswith('dtau=')), 0.1)
K0 = next((int(a[5:]) for a in sys.argv if a.startswith('lsq0=')), None)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
y = transfer(So, np.load(f), S)
if K0 is not None:
    c = stage_conditions(S, y, K0, noid=True)
    E = c['E']
    yL, _ = E.split(y)
    _, w, _, _ = proj_res(E, yL, c['rankM'])
    y = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
keep = np.ones(len(np.asarray(S.F(jnp.asarray(y)))), bool)
keep[closure_drop(S)] = False
Fr = lambda v: np.asarray(S.F(jnp.asarray(v)))[keep]
Jr = lambda v: np.asarray(S.Jf(jnp.asarray(v)))[keep]
r0 = Fr(y)
print(f"[{tag}] N={N}: equations {keep.sum()} (closure rows dropped {(~keep).sum()}), unknowns {S.ny}, |F(y0)|={np.linalg.norm(r0):.2e}", flush=True)


def correct(v, target, its=6):
    for _ in range(its):
        res = Fr(v) - target
        if np.linalg.norm(res) < 1e-12:
            break
        J = Jr(v)
        U, sv, Vt = np.linalg.svd(J, full_matrices=False)
        r = int(np.sum(sv > 1e-15 * sv[0]))
        v = v - Vt[:r].T @ ((U[:, :r].T @ res) / sv[:r])
    res = Fr(v) - target
    return v, np.linalg.norm(res), sv[r - 1], (sv[r] if r < len(sv) else 0.0), r


t0, tau = time.time(), 0.0
while tau < 1.0 and dt > 1e-6:
    tn = min(1.0, tau + dt)
    v, nr, smin, snext, r = correct(y, (1 - tn) * r0)
    if nr < 1e-9 * max(1.0, np.linalg.norm(r0)):
        tau, y = tn, v
        print(f"[{tag}] tau={tau:.5f} ok |res|={nr:.1e} rank={r}/{keep.sum()} s_min={smin:.1e} next={snext:.1e} |y|={np.linalg.norm(y):.3e} "
              f"dt={dt:.1e} t={time.time()-t0:.0f}s", flush=True)
        dt *= 1.5
        np.save(f"swarm/M2/fh_{tag}_N{N}_cur.npy", y)
    else:
        dt /= 3
        print(f"[{tag}]   reject tau={tn:.5f} (|res| {nr:.1e}, s_min {smin:.1e}), dt -> {dt:.1e}", flush=True)
F = np.linalg.norm(np.asarray(S.F(jnp.asarray(y))))
print(f"[{tag}] end tau={tau:.5f} |F_full|={F:.2e}; coef max by degree: " +
      " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)), flush=True)
if tau >= 1.0:
    np.save(f"swarm/M2/fh_{tag}_N{N}.npy", y)
