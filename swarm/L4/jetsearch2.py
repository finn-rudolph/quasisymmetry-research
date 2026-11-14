"""Harmonic-jet search for {Laplace chi = 0, T(chi) = 0} starting from an exact AXISYMMETRIC vacuum jet plus a
finite non-symmetric perturbation of relative size delta (random starts diverge: jetsearch.py).
Seed chi0 = phi + c1 z + c3 (z^3 - 3/2 z R^2) at p0 = (1, 0, 0.2), rotated so that grad chi(0) = e_z, unit |B(0)|.
Rows (T coefficients) are equilibrated per degree with the Jacobian at the seed; gauge rows chi_yz(0) = 0,
|grad F x grad G|(0) = its seed value.  Unknowns scaled per degree by the seed's rms coefficient size.
Output per start: residual, Killing defect on K-jets (K <= N-3), distance from the seed in low degrees.
Promotion (persistence test): INIT=<json from a lower N> re-solves each stored jet at this N (free coefficients of
the lower N are a prefix of those of this N; the new top coefficients start at 0); nstarts, delta are then ignored.
usage: jetsearch2.py N nstarts delta [seed0] [c1 c3]"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'C7'))
import numpy as np
import jax, jax.numpy as jnp
from scipy.optimize import least_squares
from vqs_jets import VQS
jax.config.update("jax_enable_x64", True)

N = int(sys.argv[1]); NST = int(sys.argv[2]); DELTA = float(sys.argv[3])
SEED0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
c1, c3 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0.3, 0.4)
S = VQS(N); A = S.A
i_yz = A.index[(0, 1, 1)]

p0 = jnp.array([1.0, 0.0, 0.2])
chi_ax = lambda p: jnp.arctan2(p[1], p[0]) + c1 * p[2] + c3 * (p[2] ** 3 - 1.5 * p[2] * (p[0] ** 2 + p[1] ** 2))
B0 = np.array(jax.grad(chi_ax)(p0)); b = B0 / np.linalg.norm(B0)
v = np.cross(b, [0, 0, 1.0]); s_, c_ = np.linalg.norm(v), b[2]
K_ = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
Q = np.eye(3) + K_ + K_ @ K_ * ((1 - c_) / s_ ** 2)                      # Q b = e_z
Qj = jnp.array(Q)
chi_seed = lambda x: chi_ax(p0 + Qj.T @ x) / float(np.linalg.norm(B0))
y_sym, _ = S.from_function(chi_seed)
y_sym = np.asarray(y_sym)


def parts(y):
    chi = S.chi(y); B, F, G, H = S.fgh(y)
    gF = jnp.array([c[0] for c in A.grad(F)]); gG = jnp.array([c[0] for c in A.grad(G)])
    return chi, jnp.sum(jnp.cross(gF, gG) ** 2)


cr0 = float(parts(jnp.asarray(y_sym))[1])
rowdeg = np.array([sum(A.monos[i]) for i in range(S.neq)])
J0 = np.asarray(jax.jacfwd(S.residual)(jnp.asarray(y_sym)))
w = np.ones(S.neq)
for d in range(N - 3):
    sel = rowdeg == d
    nrm = np.linalg.norm(J0[sel]) / np.sqrt(max(1, sel.sum()))
    w[sel] = 1.0 / max(nrm, 1e-300)
wj = jnp.asarray(w)


def resid(y):
    chi, cr = parts(y)
    return jnp.concatenate([S.residual(y) * wj, jnp.array([cr / cr0 - 1.0, chi[i_yz]])])


fun_j = jax.jit(resid); jac_j = jax.jit(jax.jacfwd(resid))
xs = np.array([max(np.sqrt(np.mean(y_sym[S.free_deg == d] ** 2)), 1e-8) for d in S.free_deg])


if __name__ == "__main__":
    Ks = list(range(3, N - 2))
    kd_sym = [S.killing_defect(jnp.asarray(y_sym), K) for K in Ks]
    print(f"N={N} delta={DELTA} c1={c1} c3={c3}: unknowns {S.ny}, rows {S.neq}+2; seed residual "
          f"{np.linalg.norm(fun_j(jnp.asarray(y_sym))):.1e}, seed Killing defect max {max(kd_sym):.0e}", flush=True)
    out = []
    init = os.environ.get('INIT')
    starts = []
    if init:
        for rec in json.load(open(init)):
            yy = np.zeros(S.ny); yy[:len(rec['y'])] = rec['y']; starts.append(yy)
        print(f"promotion of {len(starts)} jets from {init}", flush=True)
    for i in range(len(starts) if init else NST):
        rng = np.random.default_rng(SEED0 + i)
        y0 = starts[i] if init else y_sym + DELTA * xs * rng.normal(size=S.ny)
        t0 = time.time()
        f = lambda y: np.asarray(fun_j(jnp.asarray(y))); J = lambda y: np.asarray(jac_j(jnp.asarray(y)))
        r0 = float(np.linalg.norm(f(y0)))
        sol = least_squares(f, y0, jac=J, method="lm" if S.neq + 2 >= S.ny else "trf", x_scale=xs,
                            max_nfev=400, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        y = jnp.asarray(sol.x); res = float(np.linalg.norm(sol.fun))
        kd0 = [S.killing_defect(jnp.asarray(y0), K) for K in Ks]
        kd = [S.killing_defect(y, K) for K in Ks]
        low = S.free_deg <= N - 3
        dist = float(np.linalg.norm(((sol.x - y_sym) / xs)[low]) / np.sqrt(low.sum()))
        rec = dict(start=SEED0 + i, res0=r0, res=res, nfev=int(sol.nfev), kd0=dict(zip(Ks, kd0)), killing=dict(zip(Ks, kd)),
                   dist_low=dist, time=time.time() - t0, y=[float(t) for t in sol.x])
        out.append(rec)
        print(f"start {SEED0 + i}: res {r0:.1e} -> {res:.1e} ({sol.nfev} ev, {rec['time']:.0f}s); Killing defect start "
              f"K={Ks[-1]}:{kd0[-1]:.0e} -> by K: " + " ".join(f"{K}:{t:.0e}" for K, t in zip(Ks, kd)) +
              f"; rel. distance from seed (deg<=N-3) {dist:.2f}", flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), (f"jetsearch2_N{N}_promoted.json" if init else f"jetsearch2_N{N}_d{DELTA}_s{SEED0}.json")), "w"))
