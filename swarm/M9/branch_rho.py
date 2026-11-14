"""Continue an s-gauge sfix jet (fixed slice C0=.7, |u0|=1, e_s(0)=1, rho=1 layout) from stage N0 to Nmax in coordinates
rescaled by rho (coefficients of (xi/rho)^m: tames the growth ~3^degree), homotopy F(y) = (1-tau) F(y0) on the
identity-free system with min-norm Gauss-Newton corrector and a RELATIVE acceptance tolerance; final polish; saves
runs/brr_<tag>_N<N>.npy in the rho = 1 layout.  usage: branch_rho.py start.npy N0 Nmax tag rho"""
import sys, os, time, numpy as np, jax.numpy as jnp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
from m2lib import sfix_chart, closure_drop, stage_conditions, proj_res
f, N0, Nmax, tag, rho = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5])
OUT = os.path.join(HERE, 'runs')


def rescale(Sa, ya, Sb):
    Xa, ba, Ca, Da = Sa.unpack(jnp.asarray(ya))
    r = Sb.A.rho / Sa.A.rho
    y = np.zeros(Sb.ny); o = Sb.off
    def put(ser, free):
        out = np.zeros(len(free))
        for j, i in enumerate(free):
            m = tuple(Sb.A.monos[i]); k = Sa.A.index.get(m)
            out[j] = float(ser[k]) * r ** sum(m) if k is not None else 0.0
        return out
    for k in range(3):
        y[o[k]:o[k + 1]] = put(Xa[k], Sb.xfree[k])
    y[o[3]:o[4]] = put(ba, Sb.bfree); y[o[4]:o[5]] = put(Ca, Sb.cfree); y[o[5]:o[6]] = put(Da, Sb.pfree)
    return y


mk = lambda N, r: sfix_chart(N, rho=r, fix_Xe=r * 1.0, fix_C=0.7, fix_es=1.0)
So1 = mk(N0, 1.0)
y = rescale(So1, np.load(f), mk(N0, rho))
So = mk(N0, rho)
print(f"[{tag}] N0={N0} rescaled to rho={rho}: |F|={np.linalg.norm(np.asarray(So.F(jnp.asarray(y)))):.2e}, max|y|={np.max(np.abs(y)):.2e}", flush=True)
for N in range(N0 + 1, Nmax + 1):
    t0 = time.time()
    S = mk(N, rho); S.chunk = 32
    y = rescale(So, y, S)
    c = stage_conditions(S, y, (N + 1) // 2, noid=True)
    E = c['E']; yL, _ = E.split(y)
    _, w, _, _ = proj_res(E, yL, c['rankM'])
    y = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
    keep = np.ones(len(np.asarray(S.F(jnp.asarray(y)))), bool); keep[closure_drop(S)] = False
    Fr = lambda v: np.asarray(S.F(jnp.asarray(v)))[keep]
    Jr = lambda v: np.asarray(S.Jf(jnp.asarray(v)))[keep]
    r0 = Fr(y); n0 = np.linalg.norm(r0)
    tol = max(1e-13, 1e-7 * n0)

    def correct(v, target, its=6):
        sv, r = np.array([np.nan]), 1
        for _ in range(its):
            res = Fr(v) - target
            if np.linalg.norm(res) < 1e-3 * tol:
                break
            U, sv, Vt = np.linalg.svd(Jr(v), full_matrices=False)
            r = int(np.sum(sv > 1e-15 * sv[0]))
            v = v - Vt[:r].T @ ((U[:, :r].T @ res) / sv[:r])
        return v, np.linalg.norm(Fr(v) - target), sv[r - 1] / sv[0]
    tau, dt, nacc = 0.0, 0.25, 0
    while tau < 1.0 and dt > 1e-5:
        tn = min(1.0, tau + dt)
        v, nr, smin = correct(y, (1 - tn) * r0)
        if nr < tol:
            tau, y, dt, nacc = tn, v, dt * 1.5, nacc + 1
        else:
            dt /= 3
    v, nr, smin = correct(y, 0 * r0, its=10)
    if nr < np.linalg.norm(Fr(y)):
        y = v
    yb = rescale(S, y, mk(N, 1.0))
    F1 = np.linalg.norm(np.asarray(mk(N, 1.0).F(jnp.asarray(yb))))
    print(f"[{tag}] N={N}: tau={tau:.4f} ({nacc} steps) |F|={np.linalg.norm(Fr(y)):.2e} (rho=1 norm {F1:.2e}) |F(y0)|={n0:.1e} "
          f"s_min/s_max={smin:.1e} max|y| scaled {np.max(np.abs(y)):.1e} t={time.time()-t0:.0f}s", flush=True)
    np.save(os.path.join(OUT, f'brr_{tag}_N{N}.npy'), yb)
    if tau < 1.0:
        print(f"[{tag}] homotopy failed at N={N}", flush=True)
        break
    So = S
