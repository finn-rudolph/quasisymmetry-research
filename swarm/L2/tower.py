"""L2: near-axis tower for (W) quasisymmetry with closed toroidal lines around a regular axis.

Closed-line coordinates (C1): X(r, th, z) = sum_n r^n X_n(th, z), X_0 = axis, th = field-line time angle
(2 pi per closure, ONE toroidal turn), z labels lines, B = lam(r) X_th, p = p0 + p2 r^2.
(W) gauge: E = |X_th|^2 = E(r, th). Equations (NOTES H1):
  (a) d_z E = 0   (b) d_th g_thz = 0   (c) d_th Jac = 0 (+ gauge d_z Jac = 0)
  Q4 = -lam [d_r(lam E) - d_th(lam g_rth)] - p' = 0 (all harmonics)
Imposing everything through order N in X enforces Phi_2..Phi_N; Phi_{N+1} (a condition on X_1..X_N,
NOTES H3) is added explicitly.

Unknowns: Cartesian components of X_n, n = 0..N, z-harmonics k <= n of parity n, th-Fourier modes 0..nf;
lam_2, lam_4, ... Normalisation lam_0 = 1, p2 fixed, Jac^(1) mean = 1, axis centred, rotation fixed.
Residuals are Galerkin projections (th-modes <= nf), so the discrete count mirrors the function count.
"""
import sys, json, time, os
XS = 'jac' if os.environ.get('L2_XS', '0') == '1' else 1.0
import numpy as np
import jax
import jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


def zharm(n, kmax=None, kmin=0):
    """list of (k, 'c'/'s') with k <= n (or kmax), k = n mod 2, k >= kmin."""
    kmax = n if kmax is None else kmax
    out = []
    for k in range(n % 2, kmax + 1, 2):
        if k < kmin:
            continue
        out.append((k, 'c'))
        if k > 0:
            out.append((k, 's'))
    return out


class Tower:
    def __init__(self, N, nf, p2=-0.5, extra_phi=True, Nth=None, Nz=None, meq=None):
        self.N, self.nf, self.p2, self.extra_phi = N, nf, p2, extra_phi
        self.M = 2 * nf + 1
        self.meq = meq = nf if meq is None else meq   # th-modes kept in residuals (nf: Galerkin; 3nf: all)
        self.Nth = Nth or (3 * nf + meq + 8)
        self.Nz = Nz or (4 * N + 8)
        th = 2 * np.pi * np.arange(self.Nth) / self.Nth
        zz = 2 * np.pi * np.arange(self.Nz) / self.Nz
        self.th, self.zz = th, zz
        T = np.ones((self.Nth, self.M)); dT = np.zeros((self.Nth, self.M))
        for j in range(1, nf + 1):
            T[:, 2 * j - 1] = np.cos(j * th); T[:, 2 * j] = np.sin(j * th)
            dT[:, 2 * j - 1] = -j * np.sin(j * th); dT[:, 2 * j] = j * np.cos(j * th)
        self.T, self.dT = jnp.array(T), jnp.array(dT)
        # z bases per order
        self.H = [zharm(n) for n in range(N + 1)]
        self.Z, self.dZ = [], []
        for n in range(N + 1):
            Z = np.array([np.cos(k * zz) if t == 'c' else np.sin(k * zz) for k, t in self.H[n]])
            dZ = np.array([-k * np.sin(k * zz) if t == 'c' else k * np.cos(k * zz) for k, t in self.H[n]])
            self.Z.append(jnp.array(Z)); self.dZ.append(jnp.array(dZ))
        # unknown layout
        self.sizes = [len(self.H[n]) * 3 * self.M for n in range(N + 1)]
        self.offs = np.concatenate([[0], np.cumsum(self.sizes)])
        self.nlam = N // 2  # lam_2, lam_4, ...
        self.nx = int(self.offs[-1]) + self.nlam
        # projection matrices (th-modes 0..meq)
        Tm = np.ones((self.Nth, 2 * meq + 1))
        for j in range(1, meq + 1):
            Tm[:, 2 * j - 1] = np.cos(j * th); Tm[:, 2 * j] = np.sin(j * th)
        self.Pth_all = jnp.array(Tm.T / self.Nth)
        self.Pth_nz = jnp.array(Tm[:, 1:].T / self.Nth)
        self.groups = []

    def unpack(self, x):
        C = []
        for n in range(self.N + 1):
            c = x[self.offs[n]:self.offs[n + 1]].reshape(len(self.H[n]), 3, self.M)
            C.append(c)
        lam = [1.0] + [x[self.offs[-1] + i] for i in range(self.nlam)]
        return C, lam

    def pack(self, C, lams):
        x = np.zeros(self.nx)
        for n in range(self.N + 1):
            x[self.offs[n]:self.offs[n + 1]] = np.asarray(C[n]).ravel()
        x[self.offs[-1]:] = lams
        return x

    def fields(self, x):
        C, lam = self.unpack(x)
        X, Xt, Xz, Xtz = [], [], [], []
        for n in range(self.N + 1):
            X.append(jnp.einsum('hcf,tf,hz->ctz', C[n], self.T, self.Z[n]))
            Xt.append(jnp.einsum('hcf,tf,hz->ctz', C[n], self.dT, self.Z[n]))
            Xz.append(jnp.einsum('hcf,tf,hz->ctz', C[n], self.T, self.dZ[n]))
            Xtz.append(jnp.einsum('hcf,tf,hz->ctz', C[n], self.dT, self.dZ[n]))
        return X, Xt, Xz, Xtz, lam

    @staticmethod
    def dot(a, b):
        return jnp.sum(a * b, axis=0)

    def proj(self, R, modes, harms):
        """R [Nth, Nz] -> coefficients on th-modes ('all' or 'nz') x z-harmonics list."""
        P = self.Pth_all if modes == 'all' else self.Pth_nz
        Zb = jnp.array(np.array([np.cos(k * self.zz) if t == 'c' else np.sin(k * self.zz)
                                 for k, t in harms]) / self.Nz)
        return (P @ R @ Zb.T).ravel()

    def series(self, x):
        N = self.N
        X, Xt, Xz, Xtz, lam = self.fields(x)
        Xr = [(m + 1) * X[m + 1] for m in range(N)]
        d = self.dot
        E = [sum(d(Xt[a], Xt[n - a]) for a in range(n + 1)) for n in range(N + 1)]
        gtz = [sum(d(Xt[a], Xz[n - a]) for a in range(n + 1)) for n in range(N + 1)]
        grt = [sum(d(Xr[a], Xt[m - a]) for a in range(m + 1)) for m in range(N)]
        Jac = []
        for n in range(N + 1):
            s = 0.0
            for a in range(n):
                for b in range(n - a):
                    c = n - a - b
                    if c >= 1:
                        s = s + d(Xr[a], jnp.cross(Xt[b], Xz[c], axis=0))
            Jac.append(s)
        lamser = [0.0] * (N + 2)
        for i, l in enumerate(lam):
            lamser[2 * i] = l
        LE = [sum(lamser[i] * E[n - i] for i in range(n + 1)) for n in range(N + 1)]
        LG = [sum(lamser[i] * grt[m - i] for i in range(m + 1)) for m in range(N)]
        Q4 = []
        for m in range(N):
            t1 = sum(lamser[i] * (m + 1 - i) * LE[m + 1 - i] for i in range(m + 1))
            # d_th of LG: computed from components (LG is a grid function); use spectral derivative in th
            t2 = sum(lamser[i] * self.dth_grid(LG[m - i]) for i in range(m + 1))
            pp = 2 * self.p2 if m == 1 else 0.0
            Q4.append(-t1 + t2 - pp)
        return dict(X=X, Xt=Xt, Xz=Xz, Xtz=Xtz, E=E, gtz=gtz, grt=grt, Jac=Jac, Q4=Q4, lam=lam)

    def dth_grid(self, F):
        """spectral th-derivative of a grid function [Nth, Nz] (exact for th-modes < Nth/2)."""
        Fh = jnp.fft.rfft(F, axis=0)
        k = jnp.arange(Fh.shape[0])
        Fh = Fh * (1j * k)[:, None]
        if self.Nth % 2 == 0:
            Fh = Fh.at[-1].set(0.0)
        return jnp.fft.irfft(Fh, n=self.Nth, axis=0)

    def phi(self, S, n):
        """Phi_n = sum_{m=1}^{n-1} [ m d_z(X_m . d_th X_{n-m}) - n d_th X_m . d_z X_{n-m} ] (grid)."""
        X, Xt, Xz, Xtz = S['X'], S['Xt'], S['Xz'], S['Xtz']
        d = self.dot
        out = 0.0
        for m in range(1, n):
            out = out + m * (d(Xz[m], Xt[n - m]) + d(X[m], Xtz[n - m])) - n * d(Xt[m], Xz[n - m])
        return out

    def residual(self, x, with_groups=False):
        N = self.N
        S = self.series(x)
        res, groups = [], []

        def add(name, v):
            res.append(v); groups.append((name, int(v.shape[0])))
        for n in range(1, N + 1):
            add(f'a{n}', self.proj(S['E'][n], 'all', zharm(n, kmin=1)))
            add(f'b{n}', self.proj(S['gtz'][n], 'nz', zharm(n)))
            hz = zharm(n + 1, kmax=n - 1)
            h0 = [h for h in hz if h[0] == 0]
            h1 = [h for h in hz if h[0] > 0]
            if h0:
                add(f'c{n}', self.proj(S['Jac'][n], 'nz', h0))
            if h1:
                add(f'cg{n}', self.proj(S['Jac'][n], 'all', h1))
        for m in range(N):
            add(f'q{m}', self.proj(S['Q4'][m], 'all', zharm(m + 1)))
        if self.extra_phi:
            n = N + 1
            hz = zharm(n, kmax=n - 2)
            if hz:
                add(f'phi{n}', self.proj(self.phi(S, n), 'nz', hz))
        # normalisation and gauge
        C, lam = self.unpack(x)
        X0 = C[0][0]  # [3, M]
        g = jnp.array([100.0 * (jnp.mean(S['Jac'][1]) - 1.0), X0[0, 0], X0[1, 0], X0[2, 0],
                       X0[2, 1], X0[2, 2], X0[1, 1]])
        add('gauge', g)
        r = jnp.concatenate(res)
        if with_groups:
            return r, groups
        return r


# ------------------------------------------------------------------ initial guess
def planar_guess(tw, eps=0.35, c=1.0, nfine=4096, mu=1.0, m=2):
    """Planar peanut axis r(phi) = 1 + eps cos 2phi, sigma from the weight construction (NOTES), X1 explicit."""
    phi = 2 * np.pi * np.arange(nfine) / nfine
    rr = 1 + eps * np.cos(m * phi)   # m=2: peanut (4 inflections), m=1: limacon (2 inflections, eps>1/2)
    P = np.stack([rr * np.cos(phi), rr * np.sin(phi), 0 * phi])
    # derivatives spectrally
    def dphi(f):
        fh = np.fft.rfft(f); k = np.arange(fh.size); return np.fft.irfft(1j * k * fh, n=nfine)
    P1 = np.stack([dphi(P[i]) for i in range(3)]); P2 = np.stack([dphi(P1[i]) for i in range(3)])
    sp_ = np.linalg.norm(P1, axis=0)                      # dl/dphi
    t = P1 / sp_
    ez = np.array([0, 0, 1.0])[:, None]
    Nrm = np.cross(ez.T, t.T).T                            # e_v = e_z x t
    kap_s = np.sum(np.cross(P1.T, P2.T).T * ez, axis=0) / sp_**3   # signed curvature
    dl = sp_ * 2 * np.pi / nfine
    # weight w = exp(-beta kap_s) with oint kap_s w dl = 0
    from scipy.optimize import brentq
    fb = lambda b: np.sum(kap_s * np.exp(-b * kap_s) * dl)
    beta = brentq(fb, 0.0, 50.0)
    w = mu * np.exp(-beta * kap_s)
    integ = np.cumsum(kap_s * w * dl); integ -= integ[0]
    integ = integ - (np.arange(nfine) / nfine) * np.sum(kap_s * w * dl)   # tiny periodic fix
    sig_l = np.exp(-integ)
    Lam = np.sum(dl / sig_l)
    theta_of = 2 * np.pi * np.concatenate([[0], np.cumsum(dl / sig_l)[:-1]]) / Lam
    sigma = Lam / (2 * np.pi) * sig_l                      # dl/dtheta
    v = sigma / w
    beta_e = -1.0 / (c * w)                                # B_perp = beta e_z, beta = -|v|/(c sigma)
    A = (c / v) * Nrm + (c / sigma) * t                     # cos z part
    B = beta_e * ez * np.ones_like(phi)                    # sin z part
    # resample on a uniform theta grid
    thg = 2 * np.pi * np.arange(nfine) / nfine
    def resample(f):
        return np.interp(thg, np.concatenate([theta_of, [2 * np.pi]]), np.concatenate([f, [f[0]]]))
    X0 = np.stack([resample(P[i]) for i in range(3)])
    A_ = np.stack([resample(A[i]) for i in range(3)])
    B_ = np.stack([resample(B[i]) for i in range(3)])
    def fourier(f):
        fh = np.fft.rfft(f) / nfine
        out = np.zeros(tw.M); out[0] = fh[0].real
        for j in range(1, tw.nf + 1):
            out[2 * j - 1] = 2 * fh[j].real; out[2 * j] = -2 * fh[j].imag
        return out
    C = [np.zeros((len(tw.H[n]), 3, tw.M)) for n in range(tw.N + 1)]
    for i in range(3):
        C[0][0, i] = fourier(X0[i])
        C[1][0, i] = fourier(A_[i])   # (1,'c')
        C[1][1, i] = fourier(B_[i])   # (1,'s')
    info = dict(beta=beta, sigma_min=float(sigma.min()), sigma_max=float(sigma.max()),
                kap_min=float(kap_s.min()), kap_max=float(kap_s.max()))
    return C, info


def regroup(tw_new, C_old):
    C = [np.zeros((len(tw_new.H[n]), 3, tw_new.M)) for n in range(tw_new.N + 1)]
    for n in range(min(len(C_old), tw_new.N + 1)):
        Mo = C_old[n].shape[2]
        m = min(Mo, tw_new.M)
        C[n][:, :, :m] = C_old[n][:, :, :m]
    return C


def sym_mask(tw):
    """reflection z -> -z with zeta -> -zeta: cos parts have x,y only, sin parts z only."""
    m = np.zeros(tw.nx, bool)
    for n in range(tw.N + 1):
        blk = np.zeros((len(tw.H[n]), 3, tw.M), bool)
        for h, (k, t) in enumerate(tw.H[n]):
            if t == 'c':
                blk[h, :2] = True
            else:
                blk[h, 2] = True
        m[tw.offs[n]:tw.offs[n + 1]] = blk.ravel()
    m[tw.offs[-1]:] = True
    return m


def solve(tw, x0, max_nfev=200, verbose=0, mask=None):
    from scipy.optimize import least_squares
    if mask is not None:
        idx = jnp.array(np.where(mask)[0]); xf = jnp.array(x0)
        full = lambda y: xf.at[idx].set(y)
        f = jax.jit(lambda y: tw.residual(full(y)))
        J = jax.jit(jax.jacfwd(lambda y: tw.residual(full(y))))
        m = int(f(jnp.array(x0)[idx]).shape[0]); n = int(idx.size); pad = max(0, n - m)
        fp = lambda y: np.concatenate([np.asarray(f(y)), np.zeros(pad)])
        Jp = lambda y: np.concatenate([np.asarray(J(y)), np.zeros((pad, n))])
        sol = least_squares(fp, np.asarray(x0)[mask], jac=Jp, method='lm', xtol=1e-15, ftol=1e-15,
                            gtol=1e-15, max_nfev=max_nfev, x_scale=XS)
        sol.x = np.asarray(full(jnp.array(sol.x)))
        return sol
    f = jax.jit(tw.residual)
    CH = int(os.environ.get('L2_CHUNK', '0'))
    if CH > 0:
        @jax.jit
        def jchunk(x, V):
            _, fj = jax.linearize(tw.residual, x)
            return jax.vmap(fj)(V)
        def J(x):
            x = jnp.array(x); cols = []
            for i0 in range(0, tw.nx, CH):
                i1 = min(tw.nx, i0 + CH)
                V = jnp.zeros((CH, tw.nx)).at[jnp.arange(i1 - i0), jnp.arange(i0, i1)].set(1.0)
                cols.append(np.asarray(jchunk(x, V))[:i1 - i0].T)
            return np.concatenate(cols, axis=1)
    else:
        J = jax.jit(jax.jacfwd(tw.residual))
    m = int(f(jnp.array(x0)).shape[0]); pad = max(0, tw.nx - m)
    fp = lambda x: np.concatenate([np.asarray(f(x)), np.zeros(pad)])
    Jp = lambda x: np.concatenate([np.asarray(J(x)), np.zeros((pad, tw.nx))])
    sol = least_squares(fp, x0, jac=Jp,
                        method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=max_nfev, x_scale=XS)
    return sol


def report(tw, x):
    r, groups = tw.residual(x, with_groups=True)
    r = np.asarray(r); out = {}; i = 0
    for name, n in groups:
        out[name] = float(np.linalg.norm(r[i:i + n])); i += n
    return float(np.linalg.norm(r)), out


if __name__ == '__main__':
    pass


def fig8_guess(tw, h=0.5, c=None, mu=0.1, nfine=8192):
    """Lifted lemniscate (figure-8 axis) r = (sin t, sin t cos t, h (9 cos t - cos 3t)/8): inflection points at
    t = 0, pi only; signed curvature has zero mean, so the weight w = mu (const) works:
    sigma(l) = exp(-mu int kappa_v dl), |v| = sigma/w. X1 with q = 0 (Phi_2 is left to the solver)."""
    t = 2 * np.pi * (np.arange(nfine) + 0.5) / nfine
    R = np.stack([np.sin(t), np.sin(t) * np.cos(t), h * (9 * np.cos(t) - np.cos(3 * t)) / 8])
    R1 = np.stack([np.cos(t), np.cos(2 * t), h * (-9 * np.sin(t) + 3 * np.sin(3 * t)) / 8])
    R2 = np.stack([-np.sin(t), -2 * np.sin(2 * t), h * (-9 * np.cos(t) + 9 * np.cos(3 * t)) / 8])
    sp_ = np.linalg.norm(R1, axis=0); T = R1 / sp_
    kv = (R2 - np.sum(R2 * T, axis=0) * T) / sp_**2            # curvature vector
    kn = np.linalg.norm(kv, axis=0)
    ev = kv / kn
    # flip where the Frenet normal jumps (dot of consecutive normals < 0)
    s = 1.0; sg = np.ones(nfine)
    for i in range(1, nfine):
        if np.dot(ev[:, i], ev[:, i - 1]) < 0:
            s = -s
        sg[i] = s
    ev = ev * sg; kap = kn * sg                                 # signed curvature w.r.t. smooth e_v
    dl = sp_ * 2 * np.pi / nfine
    w = mu * np.ones(nfine)
    integ = np.cumsum(kap * w * dl); integ -= integ[0]
    integ = integ - (np.arange(nfine) / nfine) * np.sum(kap * w * dl)
    sig_l = np.exp(-integ)
    Lam = np.sum(dl / sig_l)
    theta_of = 2 * np.pi * np.concatenate([[0], np.cumsum(dl / sig_l)[:-1]]) / Lam
    sigma = Lam / (2 * np.pi) * sig_l
    v = sigma / w
    if c is None:
        c = float(np.sqrt(np.mean(sigma)) / mu)
    eperp = np.cross(T.T, ev.T).T
    beta_e = -v / (c * sigma)
    A = (c / v) * ev + (c / sigma) * T
    B = beta_e * eperp
    thg = 2 * np.pi * np.arange(nfine) / nfine
    def resample(f):
        return np.interp(thg, np.concatenate([theta_of, [2 * np.pi]]), np.concatenate([f, [f[0]]]))
    def fourier(f):
        fh = np.fft.rfft(f) / nfine
        out = np.zeros(tw.M); out[0] = fh[0].real
        for j in range(1, tw.nf + 1):
            out[2 * j - 1] = 2 * fh[j].real; out[2 * j] = -2 * fh[j].imag
        return out
    C = [np.zeros((len(tw.H[n]), 3, tw.M)) for n in range(tw.N + 1)]
    for i in range(3):
        C[0][0, i] = fourier(resample(R[i]))
        C[1][0, i] = fourier(resample(A[i]))
        C[1][1, i] = fourier(resample(B[i]))
    # spectral decay of the guess (resolution indicator)
    spec = np.abs(np.fft.rfft(resample(A[0])))[:40] / nfine
    info = dict(sigma_min=float(sigma.min()), sigma_max=float(sigma.max()), kap_min=float(kap.min()),
                kap_max=float(kap.max()), c=c, Lam=float(Lam), nflips=int(np.sum(np.diff(sg) != 0)),
                Aspec=[float(f'{x:.1e}') for x in spec[[4, 8, 12, 16, 24, 32]]])
    return C, info
