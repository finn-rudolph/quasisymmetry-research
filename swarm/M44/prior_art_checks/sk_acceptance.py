"""Calibrate qslib.acceptance on C1's exact (W)-only field (Salat-Kaiser straight ellipses, constant eccentricity,
twist alpha(z) = z + 0.3 sin z; swarm/C1/sk_weak_qs.py).  Expect: div, force at round-off; triple at round-off;
two_term and current O(1) (C, D vary from line to line); Killing defect non-zero; evaluate()['quasisymmetric'] False."""
import numpy as np
import jax.numpy as jnp
from qslib.acceptance import make_diag, qs_surface_metrics, force_residual, killing_defect, evaluate
k, sh = 1.0, 0.6
ch = np.sqrt(1 + sh**2)
def S(z):
    a = z + 0.3*jnp.sin(z)
    c2, s2 = jnp.cos(2*a), jnp.sin(2*a)
    return k*jnp.array([[ch + sh*c2, sh*s2], [sh*s2, ch - sh*c2]])
def chi(x):
    X = x[:2]; return 0.5*X @ S(x[2]) @ X
def Bf(x):
    import jax
    g = jax.grad(chi)(x); return jnp.array([g[1], -g[0], 0.0])
diag = make_diag(Bf, chi)
trS = 2*k*ch
def surface(c, n=40, m=24):
    pts = []
    for z in np.linspace(0, 2*np.pi, m, endpoint=False) + 0.1:
        Sz = np.array(S(z))
        w, V = np.linalg.eigh(Sz)
        for t in np.linspace(0, 2*np.pi, n, endpoint=False) + 0.05:
            y = np.array([np.cos(t)*np.sqrt(2*c/w[0]), np.sin(t)*np.sqrt(2*c/w[1])])
            xy = V @ y
            pts.append([xy[0], xy[1], z])
    return np.array(pts)
res = evaluate(diag, [surface(0.05), surface(0.2), surface(0.5)], dpdpsi=-trS)
for r in res["per_surface"]:
    print({kk: f"{v:.2e}" for kk, v in r.items() if kk in ("div", "force", "two_term", "current", "triple", "Bvar")})
print("killing defect", f"{res['killing']['defect']:.2e}", "| verdicts:", {kk: res[kk] for kk in ("equilibrium", "quasisymmetric", "b_varies", "no_symmetry")})
