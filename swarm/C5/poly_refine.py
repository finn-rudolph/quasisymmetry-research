"""Refine the borderline degree-3 polynomial solutions (Killing defect 1e-6..1e-5 at residual 1e-12):
continue LM with a tight tolerance and watch whether the Killing defect falls with sqrt(residual)."""
import json, numpy as np, jax.numpy as jnp
from poly_solver import Poly, lm
rows = [json.loads(l) for l in open("swarm/C5/poly_d3_nodefl.json")]
P = Poly(3, seed=4, qs=True)
for r in rows:
    if "th" not in r: continue
    th = np.array(r["th"]); out = []
    for it in range(6):
        c = P.check(jnp.asarray(th)); f = float(np.linalg.norm(np.asarray(P.res(jnp.asarray(th)))))
        out.append(f"res {f:.1e} kill {c['kill']:.1e} kill2 {c['kill2']:.1e}")
        th, f = lm(P, th, maxit=150, tol=1e-17)
    print("start", r["start"], " | ".join(out))
