"""M10 tools on top of P2's nae.py and M3's naetools.py (imported by path): stellarator-symmetric restriction of the
near-axis problem P_N about an axisymmetric base, bordered bifurcation system, second-order obstruction o.

Stellarator symmetry (theta, phi) -> (-theta, -phi), x_rf -> (x, -y, -z) in the frame rotating with phi.  Parity of a
coefficient = (theta parity: cos +1, sin -1) * (phi parity: cos +1, sin -1) * (component / field parity):
x: (+1, -1, -1) for (x_rot, y_rot, z); beta: -1 (odd field); B, G, I, iota, p': +1.  Symmetric = parity +1.
All odd gauges (theta shift, z translation, theta -> theta + g(psi), phi -> phi + f(psi)) are removed by the restriction."""
import sys, numpy as np, jax, jax.numpy as jnp
sys.path.insert(0, 'swarm/P2'); sys.path.insert(0, 'swarm/M3')
from jax.flatten_util import ravel_pytree
from nae import NAE, pad, MUS
jax.config.update("jax_enable_x64", True)


def thpar(n):
    ms = list(range(n % 2, n + 1, 2)); nc = len(ms)
    return np.array([1.0] * nc + [-1.0] * (n + 1 - nc))


def parity_tree(prob):
    K = prob.K
    ph = np.ones(K)
    for k in range(1, prob.nf + 1):
        ph[2 * k] = -1.0
    comp = np.array([1.0, -1.0, -1.0])
    z = prob.zeros()
    return {'x': [thpar(n)[:, None, None] * ph[None, :, None] * comp[None, None, :] for n in range(prob.N + 1)],
            'beta': [-thpar(n)[:, None] * ph[None, :] for n in range(prob.N)],
            'B': [thpar(n)[:, None] * ph[None, :] for n in range(1, prob.N + 1)],
            'G': np.ones(z['G'].shape), 'I': np.ones(z['I'].shape), 'iota': np.ones(z['iota'].shape),
            'pp': np.ones(z['pp'].shape)}


def parity_flat(prob):
    return np.array(ravel_pytree(parity_tree(prob))[0])


class SymNAE(NAE):
    """P2's problem with the odd (stellarator-antisymmetric) coefficients fixed at zero."""
    def mask(self):
        m = super().mask()
        par = parity_tree(self)
        return jax.tree_util.tree_map(lambda a, p: a * (p > 0), m, par)


def symmetrize(p, prob):
    par = parity_tree(prob)
    return jax.tree_util.tree_map(lambda a, s: jnp.array(np.array(a) * (s > 0)), p, par)


def tree_np(p):
    return {k: ([np.array(a) for a in v] if isinstance(v, list) else np.array(v)) for k, v in p.items()}


FIXA = {('G', None, 0): 0, ('pp', None, 0): 0}


def load_axi(raw, N, sym=True, free_pp=False):
    fix = dict(FIXA)
    if free_pp:
        fix.pop(('pp', None, 0))
    p = {k: ([jnp.array(np.array(a)[:, :1]) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
    pa = (SymNAE if sym else NAE)(N, 0, nfp=1, fix=fix)
    p = pad(p, pa)
    if sym:
        p = symmetrize(p, pa)
    return pa, p


class Modes:
    """Problem with Fourier modes 0, n, ..., nf*n (nfp = n) around an axisymmetric base (as M3's Modes), with the
    option to restrict the non-axisymmetric geometry columns to the symmetric ones."""
    def __init__(self, pa, N, n, nf, sym=True):
        self.pa, self.N, self.n, self.nf, self.sym = pa, N, n, nf, sym
        self.pr = NAE(N, nf, nfp=n, qs=True)
        self.zq0, self.unr = ravel_pytree(self.pr.zeros())
        za_full, unr_a = ravel_pytree(pa.zeros())
        lab = unr_a(np.arange(1, len(za_full) + 1, dtype=float))
        pl = np.array(ravel_pytree(pad(lab, self.pr))[0])
        self.pos = np.nonzero(pl > 0.5)[0]; self.src = (pl[self.pos] - 1).astype(int)
        L = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), self.pr.zeros())
        for k in ('x', 'beta'):
            for a in L[k]:
                for j in range(1, nf + 1):
                    a[:, 2 * j - 1] = 10 * j + 1; a[:, 2 * j] = 10 * j + 2
        self.L = np.array(ravel_pytree(L)[0])
        self.par = parity_flat(self.pr)
        self.f = jax.jit(lambda zz: self.pr.residual(self.unr(zz)))
        self.jv = jax.jit(lambda z, Vt: jax.vmap(lambda t: jax.jvp(lambda zz: self.pr.residual(self.unr(zz)), (z,), (t,))[1])(Vt))

    def geo(self, j, sym=None):
        sym = self.sym if sym is None else sym
        idx = np.nonzero((self.L == 10 * j + 1) | (self.L == 10 * j + 2))[0]
        return idx[self.par[idx] > 0] if sym else idx

    def axis_index(self, j, comp=0, part=1):
        L = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), self.pr.zeros())
        L['x'][0][0, 2 * j - 2 + part, comp] = 1.0
        return int(np.nonzero(np.array(ravel_pytree(L)[0]) > 0.5)[0][0])

    def embed(self, za_free):
        full = ravel_pytree(self.pa.unpack(za_free))[0]
        return jnp.zeros(len(self.zq0), dtype=full.dtype).at[self.pos].set(full[self.src])

    def jac(self, z, cols=None, chunk=48):
        """Jacobian (complex input allowed) restricted to the given columns (default all)."""
        z = jnp.array(z, dtype=complex); nz = z.shape[0]
        cols = np.arange(nz) if cols is None else np.asarray(cols)
        out = []
        for i in range(0, len(cols), chunk):
            c = cols[i:i + chunk]; Vt = np.zeros((chunk, nz), dtype=complex)
            Vt[np.arange(len(c)), c] = 1.0
            out.append(np.array(self.jv(z, jnp.array(Vt)))[:len(c)])
        return np.concatenate(out, 0).T


def lm(F, Jf, w, maxit=50, tol=1e-14, verbose=True, every=5, rcond=1e-13):
    r = np.array(F(w)); nr = np.linalg.norm(r)
    for it in range(maxit):
        J = Jf(w)
        U, s, Vt = np.linalg.svd(J, full_matrices=False)
        keep = s > rcond * s[0]; g = U.T @ r; best = None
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


class Bif:
    """Bordered bifurcation system and second-order obstruction at mode n of P_N, symmetric or full.
    Unknowns w = (za, vf): za = free axisymmetric entries, vf = mode-n geometry minus the normalised radial
    cos(n phi) axis coefficient (= 1) [and, if not sym, minus the radial sin coefficient (= 0)]."""
    def __init__(self, raw_z0, N, n, sym=True, free_pp=False):
        self.N, self.n, self.sym = N, n, sym
        self.pa, p0 = load_axi(raw_z0, N, sym, free_pp)
        self.za0 = np.array(self.pa.pack(p0)); self.na = len(self.za0)
        self.M1, self.M2 = Modes(self.pa, N, n, 1, sym), Modes(self.pa, N, n, 2, sym)
        M1, M2 = self.M1, self.M2
        self.ic1, self.is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
        self.g1 = np.array([i for i in M1.geo(1) if i not in (self.ic1, self.is1)])
        self.ic2, self.is2 = M2.axis_index(1, 0, 1), M2.axis_index(1, 0, 2)
        self.geo1 = np.array([i for i in M2.geo(1) if i not in (self.ic2, self.is2)])
        self.geo2 = M2.geo(2)
        self.E1 = np.array(jax.jacfwd(M1.embed)(jnp.array(self.za0)))
        self.E2 = np.array(jax.jacfwd(M2.embed)(jnp.array(self.za0)))
        self.nv = len(self.g1)
        self.fa = jax.jit(lambda z: self.pa.residual(self.pa.unpack(z)))
        self.Ja = jax.jit(jax.jacfwd(lambda z: self.pa.residual(self.pa.unpack(z))))

    def V1(self, vf):
        V = np.zeros(len(self.M1.zq0)); V[self.g1] = vf; V[self.ic1] = 1.0; return V

    def V2(self, vf):
        V1 = self.V1(vf); V = np.zeros(len(self.M2.zq0))
        g1a, g2a = self.M1.geo(1, sym=False), self.M2.geo(1, sym=False)
        V[g2a] = V1[g1a]
        return V

    def cons(self, za, vf):
        zb = np.array(self.M1.embed(jnp.array(za)))
        r1 = np.array(jax.jvp(self.M1.f, (jnp.array(zb),), (jnp.array(self.V1(vf)),))[1])
        return np.concatenate([np.array(self.fa(za)), r1])

    def cons_jac(self, za, vf, h=1e-30):
        zb = np.array(self.M1.embed(jnp.array(za)))
        cols = np.concatenate([self.M1.pos, self.g1])
        Jc = self.M1.jac(zb + 1j * h * self.V1(vf), cols)
        J, H = Jc.real, Jc.imag / h
        npos = len(self.M1.pos)
        HE = H[:, :npos] @ self.E1[self.M1.pos]
        ra = np.array(self.Ja(za))
        return np.concatenate([np.concatenate([ra, np.zeros((ra.shape[0], self.nv))], 1),
                               np.concatenate([HE, J[:, npos:]], 1)], 0)

    def project(self, za, vf, tol=1e-12, maxit=15, verbose=False):
        for it in range(maxit):
            c = self.cons(za, vf); nc = np.linalg.norm(c)
            if verbose: print("   proj it %d |C| %.2e" % (it, nc), flush=True)
            if nc < tol: break
            d = -np.linalg.lstsq(self.cons_jac(za, vf), c, rcond=1e-12)[0]
            za, vf = za + d[:self.na], vf + d[self.na:]
        return za, vf, np.linalg.norm(self.cons(za, vf))

    def q2(self, za, vf, m=8):
        """R''[V,V]/2 on the two-harmonic problem (exact: circle extraction of the t^2 coefficient)."""
        zb = np.array(self.M2.embed(jnp.array(za))); V = self.V2(vf)
        r = 1.0 / max(np.linalg.norm(V), 1.0); ts = r * np.exp(2j * np.pi * np.arange(m) / m)
        Rs = [np.array(self.M2.f(jnp.array(zb + t * V, dtype=complex))) for t in ts]
        return np.real(sum(Rs[l] * ts[l] ** (-2) for l in range(m)) / m), zb

    def Jz(self, za):
        zb = np.array(self.M2.embed(jnp.array(za)))
        cols = np.concatenate([self.M2.pos, self.geo2])
        J = self.M2.jac(zb, cols).real
        npos = len(self.M2.pos)
        return np.concatenate([J[:, :npos] @ self.E2[self.M2.pos], J[:, npos:]], 1)

    def obstruction(self, za, vf):
        q, zb = self.q2(za, vf)
        Jz = self.Jz(za)
        U, s, _ = np.linalg.svd(Jz, full_matrices=False)
        U = U[:, s > 1e-11 * s[0]]
        o = q - U @ (U.T @ q)
        return o, q, Jz, U
