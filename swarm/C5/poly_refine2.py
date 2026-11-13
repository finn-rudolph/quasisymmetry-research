"""Borderline degree-3 polynomial solutions (Killing defect ~1e-6 at residual ~1e-12): is there an EXACTLY symmetric
solution next to them?  Fix the fitted Killing vector v, add the rows w * [xi_v, B] = 0 to the system, re-solve."""
import json, numpy as np, jax, jax.numpy as jnp
from poly_solver import Poly
rows = [json.loads(l) for l in open("swarm/C5/poly_d3_nodefl.json")]
P = Poly(3, seed=4, qs=True)
def killrows(th, x):
    Bf = lambda y: P.B(th, y); d = jax.jacfwd(Bf)(x); b = Bf(x)
    return jnp.stack([d @ e for e in jnp.eye(3)] + [d @ jnp.cross(e, x) - jnp.cross(e, b) for e in jnp.eye(3)], axis=1)
Amat = jax.jit(lambda th: jax.vmap(lambda x: killrows(th, x))(P.kpts).reshape(-1, 6))
for r in rows:
    if "th" not in r: continue
    th0 = np.array(r["th"]); A = np.asarray(Amat(jnp.asarray(th0))); v = np.linalg.svd(A)[2][-1]
    aug = jax.jit(lambda th: jnp.concatenate([P.res(th), 30.0 * (Amat(th) @ jnp.asarray(v)) / np.sqrt(A.shape[0])]))
    jac = jax.jit(jax.jacfwd(aug)); th = th0.copy(); mu = 1e-6
    for it in range(60):
        rr = np.asarray(aug(jnp.asarray(th))); J = np.asarray(jac(jnp.asarray(th)))
        d = np.linalg.lstsq(np.vstack([J, np.sqrt(mu) * np.eye(th.size)]), np.concatenate([-rr, np.zeros(th.size)]), rcond=None)[0]
        if np.linalg.norm(np.asarray(aug(jnp.asarray(th + d)))) < np.linalg.norm(rr): th = th + d; mu = max(mu / 10, 1e-14)
        else: mu *= 10
    c = P.check(jnp.asarray(th)); f = float(np.linalg.norm(np.asarray(P.res(jnp.asarray(th)))))
    print(f"start {r['start']}: before res {r['res']:.1e} kill {r['kill']:.1e} | after res {f:.1e} kill {c['kill']:.1e} kill2 {c['kill2']:.1e} iso {c['iso']:.1e} | moved {np.linalg.norm(th - th0) / np.linalg.norm(th0):.1e}")
