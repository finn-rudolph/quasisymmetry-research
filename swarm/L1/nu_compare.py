"""Compare measures on saved fields: pointwise nu (rms, median, 90th pct) and the shell-normalised determinant
nu_s = det / rms_shell(|gF||gG||gH|), per shell.  usage: nu_compare.py NAME file1 [file2 ...]"""
import sys, numpy as np, jax, jax.numpy as jnp
from vac import *
from vac import full_tensors
name = sys.argv[1]; D = load(name); NFP = int(D["NFP"])


def parts(J):
    T1, T2, T3, T4 = full_tensors(J)
    Bf = lambda s: T1 + T2 @ s + 0.5 * jnp.einsum('ijk,j,k->i', T3, s, s) + jnp.einsum('ijkl,j,k,l->i', T4, s, s, s) / 6
    F = lambda s: jnp.sum(Bf(s) ** 2); G = lambda s: jnp.dot(Bf(s), jax.grad(F)(s)); H = lambda s: jnp.dot(Bf(s), jax.grad(G)(s))
    z = jnp.zeros(3); a, b, c = jax.grad(F)(z), jax.grad(G)(z), jax.grad(H)(z)
    return jnp.dot(a, jnp.cross(b, c)), jnp.linalg.norm(a) * jnp.linalg.norm(b) * jnp.linalg.norm(c)
parts = jax.jit(jax.vmap(parts))
shells = [0.1, 0.2, 0.3, 0.4, 0.5]
idx = [np.where(D["rho"] == r)[0][-200:] for r in shells]
for f in sys.argv[2:]:
    S = np.load(f); c = S["c"]; ys = S["ys"]; G = float(S["G"])
    row = []
    for r, ii in zip(shells, idx):
        J = G * phi_jets(D["X"][ii]) + basis_jets(D["X"][ii], ys, NFP) @ c
        det, nrm = (np.array(v) for v in parts(jnp.array(J)))
        nu = det / nrm
        row.append("rho %.1f: rms %.1e med %.1e p90 %.1e | shell-norm %.1e" % (r, np.sqrt(np.mean(nu ** 2)), np.median(np.abs(nu)), np.percentile(np.abs(nu), 90),
                                                                              np.sqrt(np.mean(det ** 2)) / np.sqrt(np.mean(nrm ** 2))))
    print("==", f.split("/")[-1]); print("\n".join(row), flush=True)
