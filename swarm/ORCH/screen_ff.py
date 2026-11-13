"""Surface-free screen on constant-lambda Beltrami fields made of 4 or 6 plane-wave pairs (the resonant sets that
the three-wave argument of codex A08 does not cover).  curl B = B, B = sum_j 2 Re(a_j (e1_j + i e2_j) e^{i k_j.x}).
Translations remove three phases, the scale removes one modulus.  For each wave set: random members, then
minimisation of rms nu, nu = det / (|grad F||grad G||grad H|) point by point, over moduli in [0.4, 2.5] and the free phases.
usage: screen_ff.py [nstart]"""
import sys, numpy as np, jax, jax.numpy as jnp
from scipy.optimize import least_squares
from screen import scalars
jax.config.update("jax_enable_x64", True)
t = (1 + 5 ** 0.5) / 2
SETS = {
    "tetrahedral, 4 pairs": [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)],
    "cube face diagonals, 6 pairs": [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)],
    "icosahedral, 6 pairs": [(0, 1, t), (0, -1, t), (1, t, 0), (-1, t, 0), (t, 0, 1), (t, 0, -1)],
    "cube axes + body diagonals, 7 pairs": [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)],
}


def frames(ks):
    ks = np.array(ks, float); ks /= np.linalg.norm(ks, axis=1, keepdims=True)
    e1 = np.cross(ks, [0.3, -0.5, 0.81]); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(ks, e1)
    return jnp.array(ks), jnp.array(e1), jnp.array(e2)


def make(ks, npts=128, seed=1):
    k, e1, e2 = frames(ks); n = len(ks)
    pts = jnp.array(np.random.default_rng(seed).random((npts, 3)) * 2 * np.pi * 3 ** 0.5)

    def amps(z):                       # z = (log moduli 2..n, phases 4..n)
        rho = jnp.concatenate([jnp.ones(1), jnp.exp(z[:n - 1])])
        ph = jnp.concatenate([jnp.zeros(3), z[n - 1:]])
        return rho, ph

    def res(z):
        rho, ph = amps(z)
        def B(x):
            a = k @ x + ph
            return 2 * ((rho * jnp.cos(a)) @ e1 - (rho * jnp.sin(a)) @ e2)
        F, G, H, _ = scalars(B)
        def one(x):
            gF, gG, gH = jax.grad(F)(x), jax.grad(G)(x), jax.grad(H)(x)
            return jnp.dot(gF, jnp.cross(gG, gH)), jnp.linalg.norm(gF) * jnp.linalg.norm(gG) * jnp.linalg.norm(gH)
        d, nn = jax.vmap(one)(pts)
        return d / (nn + 1e-300)                 # nu, point by point (see screen_vac.py for why not globally)
    return jax.jit(res), jax.jit(jax.jacfwd(res)), 2 * n - 4


if __name__ == "__main__":
    nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rng = np.random.default_rng(7); L = np.log(2.5)
    for name, ks in SETS.items():
        res, jac, npar = make(ks); n = len(ks)
        lo = np.concatenate([-L * np.ones(n - 1) + np.log(2.5 * 0.4) * 0 - 0, -np.inf * np.ones(n - 3)])
        lo[:n - 1] = np.log(0.4); hi = np.concatenate([L * np.ones(n - 1), np.inf * np.ones(n - 3)])
        g = lambda z: float(np.sqrt(np.mean(np.array(res(jnp.array(z))) ** 2)))
        z0s = [np.concatenate([rng.uniform(np.log(0.4), L, n - 1), rng.uniform(0, 2 * np.pi, n - 3)]) for _ in range(nstart)]
        rand = np.array([g(z) for z in z0s])
        best = []
        for z0 in z0s:
            sol = least_squares(lambda z: np.array(res(jnp.array(z))), z0, jac=lambda z: np.array(jac(jnp.array(z))), bounds=(lo, hi), max_nfev=200)
            best.append((g(sol.x), sol.x))
        best.sort(key=lambda b: b[0])
        zb = best[0][1]
        # the same minimiser on an independent sample of points (a true zero stays zero)
        res2, _, _ = make(ks, npts=256, seed=5)
        chk = float(np.sqrt(np.mean(np.array(res2(jnp.array(zb))) ** 2)))
        print("%-36s params %2d | random members: min %.2e median %.2e | after minimisation (%d starts): min %.2e, 5th %.2e, median %.2e | best on fresh points %.2e | moduli %s"
              % (name, npar, rand.min(), np.median(rand), nstart, best[0][0], best[min(4, nstart - 1)][0], np.median([b[0] for b in best]), chk,
                 np.round(np.exp(zb[:n - 1]), 2)), flush=True)
