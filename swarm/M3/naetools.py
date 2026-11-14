"""Tools on top of P2's nae.py (imported by path): axisymmetric base <-> mode-n problems, Jacobians, and exact
second derivatives by complex step (the residual is polynomial, hence holomorphic)."""
import sys, numpy as np, jax, jax.numpy as jnp
sys.path.insert(0, 'swarm/P2')
from jax.flatten_util import ravel_pytree
from nae import NAE, pad, MUS
jax.config.update("jax_enable_x64", True)

FIXA = {('G', None, 0): 0, ('pp', None, 0): 0}


def load_axi(raw, N):
    p = {k: ([jnp.array(np.array(a)[:, :1]) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
    pa = NAE(N, 0, nfp=1, fix=FIXA)
    return pa, pad(p, pa)


class Modes:
    """Problem with Fourier modes 0, n, 2n, ..., nf*n (nfp = n), built around an axisymmetric base."""
    def __init__(self, pa, N, n, nf, nphi=None):
        self.pa, self.N, self.n, self.nf = pa, N, n, nf
        self.pr = NAE(N, nf, nfp=n, qs=True, nphi=nphi)
        self.zq0, self.unr = ravel_pytree(self.pr.zeros())
        za_full, unr_a = ravel_pytree(pa.zeros())
        lab = unr_a(np.arange(1, len(za_full) + 1, dtype=float))
        pl = np.array(ravel_pytree(pad(lab, self.pr))[0])
        self.pos = np.nonzero(pl > 0.5)[0]; self.src = (pl[self.pos] - 1).astype(int)
        # labels of mode-j geometry columns (x, beta) and B columns
        self.lab = {}
        L = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), self.pr.zeros())
        for k in ('x', 'beta'):
            for a in L[k]:
                for j in range(1, nf + 1):
                    a[:, 2 * j - 1] = 10 * j + 1; a[:, 2 * j] = 10 * j + 2
        self.L = np.array(ravel_pytree(L)[0])
        self.nres = int(self.pr.residual(self.pr.zeros()).shape[0])

    def geo(self, j, part=None):
        """flat indices of mode-j geometry coefficients (part 1 = cos, 2 = sin, None = both)"""
        if part is None:
            return np.nonzero((self.L == 10 * j + 1) | (self.L == 10 * j + 2))[0]
        return np.nonzero(self.L == 10 * j + part)[0]

    def embed(self, za_free):
        full = ravel_pytree(self.pa.unpack(za_free))[0]
        return jnp.zeros(len(self.zq0), dtype=full.dtype).at[self.pos].set(full[self.src])

    def axis_index(self, j, comp=0, part=1):
        """flat index of the x_0 coefficient (m=0, Fourier column 2j-1 (cos) or 2j (sin), component comp)"""
        L = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), self.pr.zeros())
        L['x'][0][0, 2 * j - 2 + part, comp] = 1.0
        return int(np.nonzero(np.array(ravel_pytree(L)[0]) > 0.5)[0][0])

    def res(self, z):
        return self.pr.residual(self.unr(z))

    def jac(self, z):
        return np.array(jax.jacfwd(self.res)(jnp.array(z)))

    def jac_cs(self, z, v, h=1e-30):
        """J(z) and R''(z)[v, .] via complex step"""
        zc = jnp.array(z, dtype=complex) + 1j * h * jnp.array(v, dtype=complex)
        Jc = np.array(jax.jacfwd(lambda zz: self.pr.residual(self.unr(zz)), holomorphic=True)(zc))
        return Jc.real, Jc.imag / h

    def hess_vv(self, z, v, h=1e-30):
        """R''(z)[v, v] via complex step of the directional derivative (jvp)"""
        zc = jnp.array(z, dtype=complex) + 1j * h * jnp.array(v, dtype=complex)
        jv = jax.jvp(lambda zz: self.pr.residual(self.unr(zz)), (zc,), (jnp.array(v, dtype=complex),))[1]
        return np.array(jv.imag) / h


def lm(F, Jf, w, maxit=50, tol=1e-14, verbose=True, every=5):
    r = np.array(F(w)); nr = np.linalg.norm(r)
    for it in range(maxit):
        J = Jf(w)
        U, s, Vt = np.linalg.svd(J, full_matrices=False)
        keep = s > 1e-13 * s[0]; g = U.T @ r; best = None
        for mu in MUS:
            dz = -Vt.T @ np.where(keep, s * g / (s ** 2 + mu * s[0] ** 2), 0.0)
            r2 = np.array(F(w + dz)); n2 = np.linalg.norm(r2)
            if np.isfinite(n2) and (best is None or n2 < best[0]):
                best = (n2, dz, r2, mu)
        if best is None or best[0] >= nr:
            if verbose: print("  lm stalled at %.3e" % nr, flush=True)
            break
        nr, w, r = best[0], w + best[1], best[2]
        if verbose and (it % every == 0 or nr < tol): print("  it %d |F| %.3e mu %.0e" % (it, nr, best[3]), flush=True)
        if nr < tol: break
    return w, nr
