"""Near-axis tower with the axis shape among the unknowns (P2).

Boozer coordinates (r, th, ph), psi = r^2/2, th = helical angle, u ~ d/dph at fixed th.
Unknown: x(r,th,ph) = sum_n r^n x_n(th,ph) in Cartesian components, x_n a trigonometric polynomial in th of
degree n and parity n, Fourier series in ph (modes <= nf).  beta = sum r^n beta_n likewise.
Quasisymmetry: B(r,th) = 1 + sum_n r^n B_n(th) with constant coefficients.
Equations (Dx = x_ph + iota x_th, sg = (G + iota I)/B^2, ' = d/dpsi):
  E1  Dx . x_r           = r beta sg
  E2  Dx . x_th          = I sg
  E3  Dx . x_ph          = G sg
  E4  x_r . (x_th x x_ph) = r sg
  E5  D beta             = G' + iota I' + p' sg
Problem P_N: unknowns x_0..x_N, beta_0..beta_{N-1}; equations E2,E3,E4 at orders <= N, E1,E5 at orders <= N-1.
Every exact analytic solution with a regular axis solves P_N for all N.
"""
import numpy as np
import jax
import jax.numpy as jnp
from jax.flatten_util import ravel_pytree

jax.config.update("jax_enable_x64", True)


class NAE:
    def __init__(self, N, nf, nphi=None, qs=True, fix_axis=False, fix=None, nfp=1):
        self.N, self.nf, self.qs, self.nfp = N, nf, qs, nfp
        self.nphi = nphi or (4 * nf + 3)
        self.nth = 2 * (N + 3) + 1
        ph = 2 * np.pi * np.arange(self.nphi) / (self.nphi * nfp)
        th = 2 * np.pi * np.arange(self.nth) / self.nth
        self.ph, self.th = ph, th
        cols, dcols = [np.ones_like(ph)], [np.zeros_like(ph)]
        for k in range(1, nf + 1):
            q = k * nfp
            cols += [np.cos(q * ph), np.sin(q * ph)]
            dcols += [-q * np.sin(q * ph), q * np.cos(q * ph)]
        self.F, self.dF = jnp.array(np.stack(cols, 1)), jnp.array(np.stack(dcols, 1))
        self.K = 2 * nf + 1
        self.T, self.dT = [], []
        for n in range(N + 2):
            ms = list(range(n % 2, n + 1, 2))
            c = [np.cos(m * th) for m in ms] + [np.sin(m * th) for m in ms if m > 0]
            d = [-m * np.sin(m * th) for m in ms] + [m * np.cos(m * th) for m in ms if m > 0]
            self.T.append(jnp.array(np.stack(c, 1)))
            self.dT.append(jnp.array(np.stack(d, 1)))
        self.fix_axis = fix_axis
        self.fix = fix or {}

    # ---- parameters -------------------------------------------------------------------------------
    def zeros(self):
        N, K = self.N, self.K
        return {
            'x': [jnp.zeros((n + 1, K, 3)) for n in range(N + 1)],
            'beta': [jnp.zeros((n + 1, K)) for n in range(N)],
            'B': [jnp.zeros((n + 1, K)) for n in range(1, N + 1)],
            'G': jnp.zeros((N + 1) // 2 + 1),
            'I': jnp.zeros((N + 1) // 2),
            'iota': jnp.zeros((N - 1) // 2 + 1),
            'pp': jnp.zeros((N - 1) // 2 + 1),
        }

    def mask(self):
        """1 = free parameter."""
        m = jax.tree_util.tree_map(lambda a: np.ones(a.shape), self.zeros())
        if self.qs:
            for b in m['B']:
                b[:, 1:] = 0.0
        if self.fix_axis:
            m['x'][0][:] = 0.0
        for key, val in self.fix.items():          # e.g. {'I': 0} fixes all of I; {('B',0): 0} fixes B_1
            if isinstance(key, tuple) and len(key) == 3 and key[1] is None:   # ('pp', None, 0)
                m[key[0]][key[2]] = 0.0
            elif isinstance(key, tuple) and len(key) == 3:   # single entry: ('x', 0, (0, 1, 0))
                m[key[0]][key[1]][key[2]] = 0.0
            elif isinstance(key, tuple):
                m[key[0]][key[1]][:] = 0.0
            else:
                m[key][:] = 0.0
        return m

    def pack(self, p):
        z, unravel = ravel_pytree(p)
        mk, _ = ravel_pytree(self.mask())
        idx = np.nonzero(np.array(mk) > 0.5)[0]
        self._unravel, self._idx, self._base = unravel, idx, z
        return np.array(z[idx])

    def unpack(self, zf):
        return self._unravel(self._base.at[self._idx].set(zf))

    # ---- series ------------------------------------------------------------------------------------
    def residual_parts(self, p):
        N, F, dF, T, dT = self.N, self.F, self.dF, self.T, self.dT
        X = [jnp.einsum('tm,pk,mkc->tpc', T[n], F, p['x'][n]) for n in range(N + 1)]
        Xt = [jnp.einsum('tm,pk,mkc->tpc', dT[n], F, p['x'][n]) for n in range(N + 1)]
        zh = jnp.array([0.0, 0.0, 1.0])            # x is stored in the frame rotating with phi about z
        Xp = [jnp.einsum('tm,pk,mkc->tpc', T[n], dF, p['x'][n]) + jnp.cross(zh, X[n]) for n in range(N + 1)]
        be = [jnp.einsum('tm,pk,mk->tp', T[n], F, p['beta'][n]) for n in range(N)]
        bet = [jnp.einsum('tm,pk,mk->tp', dT[n], F, p['beta'][n]) for n in range(N)]
        bep = [jnp.einsum('tm,pk,mk->tp', T[n], dF, p['beta'][n]) for n in range(N)]
        one = jnp.ones((self.nth, self.nphi))
        Bs = [one] + [jnp.einsum('tm,pk,mk->tp', T[n], F, p['B'][n - 1]) for n in range(1, N + 1)]

        def flux(arr, first):                      # coefficients of r^first, r^(first+2), ...
            out = [0.0] * (N + 4)
            for j in range(arr.shape[0]):
                out[first + 2 * j] = arr[j]
            return out
        Gs, Is, io, pps = flux(p['G'], 0), flux(p['I'], 2), flux(p['iota'], 0), flux(p['pp'], 0)

        def cm(a, b, k):
            return sum(a[i] * b[k - i] for i in range(k + 1) if i < len(a) and k - i < len(b))

        def dot(a, b):
            return jnp.sum(a * b, -1)

        Dx = [Xp[k] + sum(io[j] * Xt[k - j] for j in range(k + 1)) for k in range(N + 1)]
        b2 = [cm(Bs, Bs, k) for k in range(N + 1)]
        ib2 = [one]
        for k in range(1, N + 1):
            ib2.append(-sum(b2[j] * ib2[k - j] for j in range(1, k + 1)))
        GI = [Gs[k] + cm(io, Is, k) for k in range(N + 1)]
        sg = [cm(GI, ib2, k) for k in range(N + 1)]

        R3 = [sum(dot(Dx[i], Xp[k - i]) for i in range(k + 1)) - cm(Gs, sg, k) for k in range(N + 1)]
        R2 = [sum(dot(Dx[i], Xt[k - i]) for i in range(k + 1)) - cm(Is, sg, k) for k in range(1, N + 1)]
        R4 = []
        for k in range(1, N + 1):
            acc = 0.0
            for a in range(1, k + 1):
                for b in range(1, k + 2 - a):
                    c = k + 1 - a - b
                    if c <= N and b <= N:
                        acc = acc + a * dot(X[a], jnp.cross(Xt[b], Xp[c]))
            R4.append(acc - sg[k - 1])
        R1 = []
        for k in range(N):
            acc = sum(b * dot(Dx[k + 1 - b], X[b]) for b in range(1, k + 2))
            if k >= 1:
                acc = acc - cm(be, sg, k - 1)
            R1.append(acc)
        R5 = []
        for k in range(N):
            Db = bep[k] + sum(io[j] * bet[k - j] for j in range(k + 1))
            Gp = (k + 2) * Gs[k + 2]
            Ip = [(j + 2) * Is[j + 2] for j in range(k + 1)]
            R5.append(Db - Gp - cm(io, Ip, k) - cm(pps, sg, k))
        return {'E1': R1, 'E2': R2, 'E3': R3, 'E4': R4, 'E5': R5}

    def residual(self, p):
        parts = self.residual_parts(p)
        return jnp.concatenate([jnp.ravel(a) for key in ('E1', 'E2', 'E3', 'E4', 'E5') for a in parts[key]]) \
            / np.sqrt(self.nth * self.nphi)

    # ---- solve -------------------------------------------------------------------------------------
    def solve(self, p0, tol=1e-15, max_nfev=200, verbose=0, method='trf'):
        from scipy.optimize import least_squares
        z0 = self.pack(p0)
        f = jax.jit(lambda z: self.residual(self.unpack(z)))
        J = jax.jit(jax.jacfwd(lambda z: self.residual(self.unpack(z))))
        sol = least_squares(lambda z: np.array(f(z)), z0, jac=lambda z: np.array(J(z)), method=method,
                            xtol=tol, ftol=tol, gtol=tol, max_nfev=max_nfev, verbose=verbose)
        self._f, self._J = f, J
        return self.unpack(sol.x), float(np.linalg.norm(sol.fun)), sol

    def nullity(self, p, rtol=1e-9):
        z = self.pack(p)
        J = np.array(jax.jacfwd(lambda zz: self.residual(self.unpack(zz)))(z))
        s = np.linalg.svd(J, compute_uv=False)
        return int(np.sum(s < rtol * s[0])), s, J.shape

    # ---- diagnostics -------------------------------------------------------------------------------
    def axis_geometry(self, p):
        F = np.array(self.F)
        c = np.array(p['x'][0][0])                 # [K,3], rotating frame
        nfp = self.nfp
        def dcoef(c):                              # d/dphi + z x  on coefficients
            out = np.zeros_like(c)
            for k in range(1, self.nf + 1):
                out[2 * k - 1] = k * nfp * c[2 * k]
                out[2 * k] = -k * nfp * c[2 * k - 1]
            out[:, 0] -= c[:, 1]
            out[:, 1] += c[:, 0]
            return out
        c1 = dcoef(c); c2 = dcoef(c1); c3 = dcoef(c2)
        d1, d2, d3 = F @ c1, F @ c2, F @ c3
        cr = np.cross(d1, d2)
        sp = np.linalg.norm(d1, axis=1)
        kappa = np.linalg.norm(cr, axis=1) / sp ** 3
        tau = np.einsum('ij,ij->i', cr, d3) / np.sum(cr ** 2, axis=1)
        nonax = float(np.linalg.norm(c[1:]) / np.linalg.norm(c[0]))
        return {'speed_var': float(sp.std() / sp.mean()), 'kappa_mean': float(kappa.mean()),
                'kappa_var': float(kappa.std() / kappa.mean()), 'tau_max': float(np.abs(tau).max()),
                'kappa': kappa, 'tau': tau, 'L': float(sp.mean() * 2 * np.pi), 'nonax': nonax,
                't': d1 / sp[:, None], 'c1': c1, 'c2': c2}

    def nonax(self, p):
        """Norm of all phi-dependent coefficients of x (rotating frame) over the norm of the phi-independent ones."""
        num = sum(float(jnp.sum(a[:, 1:] ** 2)) for a in p['x'])
        den = sum(float(jnp.sum(a[:, :1] ** 2)) for a in p['x'])
        return (num / den) ** 0.5


def pad(p_small, big):
    """Embed the parameters of a lower-order / lower-resolution problem into a bigger one (zero padding)."""
    q = big.zeros()
    out = {}
    for key in q:
        if isinstance(q[key], list):
            lst = []
            for n, a in enumerate(q[key]):
                a = np.array(a)
                if n < len(p_small[key]):
                    s = np.array(p_small[key][n])
                    k = min(a.shape[1], s.shape[1])
                    a[:, :k] = s[:, :k]
                lst.append(jnp.array(a))
            out[key] = lst
        else:
            a = np.array(q[key])
            s = np.array(p_small[key])
            k = min(len(a), len(s))
            a[:k] = s[:k]
            out[key] = jnp.array(a)
    return out


def initial_guess(prob, rc, zs, etabar=1.0, iota=0.3):
    """Axis R = sum rc_j cos(j nfp phi), z = sum zs_j sin(j nfp phi), reparametrised to constant speed;
    circular cross-section in the Frenet frame; B_1 = etabar cos(th).  Stored in the rotating frame."""
    nfp = prob.nfp
    M = 8192
    phi = 2 * np.pi * np.arange(M) / M
    def curve(ph):
        R = sum(c * np.cos(j * nfp * ph) for j, c in enumerate(rc))
        Z = sum(c * np.sin(j * nfp * ph) for j, c in enumerate(zs))
        return R, Z
    R, Z = curve(phi)
    xyz = np.stack([R * np.cos(phi), R * np.sin(phi), Z], 1)
    d = np.fft.ifft(1j * np.fft.fftfreq(M, 1.0 / M)[:, None] * np.fft.fft(xyz, axis=0), axis=0).real
    sp = np.linalg.norm(d, axis=1)
    # arclength as a function of phi by spectral integration
    sph = np.fft.fft(sp); kk = np.fft.fftfreq(M, 1.0 / M)
    osc = np.zeros(M, complex); osc[1:] = sph[1:] / (1j * kk[1:])
    ell = sp.mean() * phi + np.fft.ifft(osc).real
    ell = ell - ell[0]
    L = sp.mean() * 2 * np.pi
    phg = prob.ph
    phi_of = np.interp(L * phg / (2 * np.pi), np.concatenate([ell, [L]]), np.concatenate([phi, [2 * np.pi]]))
    for _ in range(3):                              # Newton polish of ell(phi_of) = L phg / 2pi
        e = np.interp(phi_of, np.concatenate([phi, [2 * np.pi]]), np.concatenate([ell, [L]]))
        s_ = np.interp(phi_of, np.concatenate([phi, [2 * np.pi]]), np.concatenate([sp, [sp[0]]]))
        phi_of = phi_of - (e - L * phg / (2 * np.pi)) / s_
    Rg, Zg = curve(phi_of)
    dl = phi_of - phg
    xg = np.stack([Rg * np.cos(dl), Rg * np.sin(dl), Zg], 1)      # rotating frame
    Fm, dFm = np.array(prob.F), np.array(prob.dF)
    c0 = np.linalg.lstsq(Fm, xg, rcond=None)[0]
    p = prob.zeros()
    p['x'][0] = jnp.array(c0[None])
    zh = np.array([0.0, 0.0, 1.0])
    d1 = dFm @ c0 + np.cross(zh, Fm @ c0)
    c1 = np.linalg.lstsq(Fm, d1, rcond=None)[0]
    d2 = dFm @ c1 + np.cross(zh, Fm @ c1)
    t = d1 / np.linalg.norm(d1, axis=1)[:, None]
    nn = d2 - np.sum(d2 * t, 1)[:, None] * t
    kap = np.linalg.norm(nn, axis=1) / np.sum(d1 ** 2, axis=1)
    nn = nn / np.linalg.norm(nn, axis=1)[:, None]
    bb = np.cross(t, nn)
    if prob.N >= 1:                                 # exact first-order solution with sigma = 0
        cn = np.linalg.lstsq(Fm, nn * (etabar / kap)[:, None], rcond=None)[0]
        cb = np.linalg.lstsq(Fm, bb * (kap / etabar)[:, None], rcond=None)[0]
        p['x'][1] = jnp.array(np.stack([cn, cb], 0))
        B1 = np.zeros((2, prob.K)); B1[0, 0] = etabar
        p['B'][0] = jnp.array(B1)
    G = np.zeros(p['G'].shape); G[0] = L / (2 * np.pi)
    p['G'] = jnp.array(G)
    io = np.zeros(p['iota'].shape); io[0] = iota
    p['iota'] = jnp.array(io)
    return p


def make_jac(fun, n, chunk=96):
    """Jacobian by forward mode in column chunks (keeps memory under the 3 GB cap)."""
    jvp = jax.jit(lambda z, V: jax.vmap(lambda v: jax.jvp(fun, (z,), (v,))[1])(V))
    eye = np.eye(n)
    def J(z):
        cols = []
        for i in range(0, n, chunk):
            V = eye[i:i + chunk]
            k = V.shape[0]
            if k < chunk:
                V = np.concatenate([V, np.zeros((chunk - k, n))], 0)
            cols.append(np.array(jvp(z, V))[:k])
        return np.concatenate(cols, 0).T
    return J


MUS = [0.0] + [10.0 ** (-k) for k in (14, 12, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0)]


def gn_solve(prob, p0, maxit=80, rcond=1e-12, tol=1e-13, verbose=False, mu0=None, stag=0.0):
    """Levenberg-Marquardt through the SVD of the Jacobian with a search over the damping at every step:
    dz(mu) = -V diag(s/(s^2 + mu s0^2)) U^T r (singular values below rcond*s0 dropped); the mu with the smallest
    new residual is taken.  Rank-deficiency safe (minimum-norm steps)."""
    z = prob.pack(p0)
    fun = lambda zz: prob.residual(prob.unpack(zz))
    f = jax.jit(fun)
    Jf = make_jac(fun, len(z))
    r = np.array(f(z)); nr = np.linalg.norm(r)
    hist = [nr]
    for it in range(maxit):
        J = Jf(z)
        U, s, Vt = np.linalg.svd(J, full_matrices=False)
        keep = s > rcond * s[0]
        g = U.T @ r
        best = None
        for mu in MUS:
            dz = -Vt.T @ np.where(keep, s * g / (s ** 2 + mu * s[0] ** 2), 0.0)
            r2 = np.array(f(z + dz)); n2 = np.linalg.norm(r2)
            if np.isfinite(n2) and (best is None or n2 < best[0]):
                best = (n2, dz, r2, mu)
        if best is None or best[0] >= nr:
            break
        nr, z, r = best[0], z + best[1], best[2]
        hist.append(nr)
        if verbose:
            print("  it %d |r| %.3e mu %.0e rank %d/%d" % (it, nr, best[3], keep.sum(), len(s)), flush=True)
        if nr < tol or (stag and len(hist) > 8 and hist[-1] > (1 - stag) * hist[-7]):
            break
    return prob.unpack(z), nr, hist
