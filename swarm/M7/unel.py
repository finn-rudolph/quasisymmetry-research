"""M7: UNELIMINATED periodic tower: every frame component of X_1..X_N is an unknown Fourier series in th, and the
equations are imposed as residuals (each involves at most two th-derivatives of unknowns; no division by sig'
anywhere, so the curvature-zero conditions are implicit). v-frame data as in per_tower.py:
sig' = s1 sin(th) exp(h), nu = exp(eta), kv = -sig' nu/sig^3, twist tau.
Residuals (grid values, weight 1/sqrt(Nth); "flat" = minus its th-mean):
  n = 1: sig T_1 - cos z (c_a = 1, c_b = 0), E^(1) harmonics, Jac^(1) - j1 (j1 fixed)
  n >= 2: (a) E^(n) non-mean harmonics; (b) flat(g_thz^(n)) all harmonics; (c) Jac^(n): non-mean harmonics
          <= n-1 (gauge) and flat(mean); (d') flat(g_rth^(n-1)) non-mean; (e) flat(Q^(n-1)) for n even
  Phi_{N+1}: flat, harmonics <= N-1.   Plus periodicity of sig (mean sig' = 0).
Count (L2): 3 + sum F_n data/free functions vs sum C_n conditions; here 3(n+1) components per order.
"""
import numpy as np
import jax
import jax.numpy as jnp
from per_tower import PerTower, Pf, dot, cross, vec, zharm, PT, ssum


class UnelTower(PerTower):
    def __init__(self, N, M, Nth=None, Nz=None, planar=False):
        super().__init__(N, M, Nth=Nth, Nz=Nz, planar=planar)
        nf = 2 * M + 1
        lay = [('h', 2 * M), ('s1', 1), ('eta', nf), ('tau', nf), ('j1', 1)]
        for n in range(1, N + 1):
            for i, hh in enumerate(zharm(n)):
                for c in range(3):
                    lay.append((f'X{n}_{hh[0]}{hh[1]}_{c}', nf))
        for n in range(2, N + 1):
            if n % 2 == 0:
                lay.append((f'lam{n}', 1))
        self.lay = lay
        off = 0
        self.sl = {}
        for nm, sz in lay:
            self.sl[nm] = slice(off, off + sz); off += sz
        self.nfull = off
        free = np.ones(self.nfull, bool)
        if planar:
            free[self.sl['tau']] = False
            for n in range(1, N + 1):
                for hh in zharm(n):
                    # T, Pv even in z (cos), Pw odd (sin)
                    for c in range(3):
                        even = (c < 2)
                        if (hh[1] == 'c') != even:
                            free[self.sl[f'X{n}_{hh[0]}{hh[1]}_{c}']] = False
        self.free = free
        self.ifree = np.where(free)[0]
        self.nx = len(self.ifree)

    def flat(self, F):
        return F.c - F.c.mean(-1, keepdims=True)

    def build_u(self, xf):
        g = lambda nm: xf[self.sl[nm]]
        hfun = self.Fs[:, 1:] @ g('h')
        s1 = g('s1')[0]
        sigp = s1 * self.sinth * jnp.exp(hfun)
        mean_sp = jnp.mean(sigp)
        Fh = jnp.fft.rfft(sigp - mean_sp)
        kk = PT.kth
        anti = jnp.where(kk > 0, Fh / (1j * jnp.where(kk > 0, kk, 1.0)), 0.0)
        sig = Pf(1.0 + jnp.fft.irfft(anti, n=self.Nth))
        self.per_res = mean_sp
        nu = Pf(jnp.exp(self.Fs @ g('eta')))
        tau = Pf(self.Fs @ g('tau'))
        kv = -(Pf(sigp) * nu) / (sig * sig * sig)
        self.sk, self.st = sig * kv, sig * tau
        zero = self.zf(Pf(jnp.zeros(self.Nth)))
        X = [None]
        for n in range(1, self.N + 1):
            hs = zharm(n)
            comps = []
            for c in range(3):
                C = jnp.stack([self.Fs @ g(f'X{n}_{hh[0]}{hh[1]}_{c}') for hh in hs])
                comps.append(self.synth(Pf(C), hs))
            X.append(vec(*comps))
        Xt = [vec(self.zf(sig), zero, zero)] + [self.dth(X[n]) for n in range(1, self.N + 1)]
        Xz = [None] + [self.vdz(X[n]) for n in range(1, self.N + 1)]
        lam = {0: 1.0}
        for n in range(2, self.N + 1):
            if n % 2 == 0:
                lam[n] = g(f'lam{n}')[0]
        return dict(X=X, Xt=Xt, Xz=Xz, sig=sig, nu=nu, tau=tau, kv=kv, lam=lam, j1=g('j1')[0])

    def residual(self, xfree, xfixed=None, parts=False):
        xf = self.full(xfree, xfixed)
        B = self.build_u(xf)
        X, Xt, Xz, sig, lam = B['X'], B['Xt'], B['Xz'], B['sig'], B['lam']
        N = self.N
        sc = 1.0 / np.sqrt(self.Nth)
        res, groups = [], []

        def add(nm, arr):
            v = arr.ravel() * sc
            res.append(v); groups.append((nm, int(v.shape[0])))
        # n = 1
        T1 = self.proj(Pf(X[1].c[0]), zharm(1)).c
        add('b1', (T1 * sig.c)[0] - 1.0); add('b1s', (T1 * sig.c)[1])
        for n in range(1, N + 1):
            E = ssum([dot(Xt[a], Xt[n - a]) for a in range(0, n + 1)])
            add(f'a{n}', self.proj(E, zharm(n, kmin=1)).c)
            if n >= 2:
                G = ssum([dot(Xt[a], Xz[n - a]) for a in range(0, n) if n - a >= 1])
                add(f'b{n}', self.flat(self.proj(G, zharm(n))))
            J = self.jac(n, X, Xt, Xz)
            hz = zharm(n + 1, kmax=n - 1)
            h0 = [hh for hh in hz if hh[0] == 0]
            h1 = [hh for hh in hz if hh[0] > 0]
            if n == 1:
                add('c1', self.proj(J, [(0, 'c')]).c - B['j1'])
            else:
                if h0:
                    add(f'c{n}m', self.flat(self.proj(J, h0)))
                if h1:
                    add(f'c{n}', self.proj(J, h1).c)
            if n >= 2:
                m = n - 1
                Gr = ssum([dot(X[a], Xt[m + 1 - a]) * float(a) for a in range(1, m + 2)])
                hnm = zharm(m + 1, kmin=1)
                add(f'd{m}', self.flat(self.proj(Gr, hnm)))
                if n % 2 == 0:
                    Q = self.Qmean(m, X, Xt, lam, 0.0)
                    add(f'e{m}', self.flat(Q))
        hz = zharm(N + 1, kmax=N - 1)
        if self.planar:
            hz = [hh for hh in hz if hh[1] == 's']
        add(f'phi{N + 1}', self.flat(self.proj(self.phi(N + 1, X, Xt, Xz), hz)))
        res.append(jnp.atleast_1d(self.per_res) * 10.0); groups.append(('per', 1))
        r = jnp.concatenate(res)
        if parts:
            return r, groups, B
        return r

    def from_elim(self, Bel, xf_el, sl_el):
        """initial guess from an eliminated PerTower build (same Nth grid assumed)."""
        xf = np.zeros(self.nfull)
        for nm in ('h', 's1', 'eta', 'tau', 'j1'):
            xf[self.sl[nm]] = xf_el[sl_el[nm]]
        lstsq = np.linalg.pinv(np.array(self.Fs))
        for n in range(1, self.N + 1):
            hs = zharm(n)
            for c in range(3):
                C = np.array(self.proj(Pf(Bel['X'][n].c[c]), hs).c)
                for i, hh in enumerate(hs):
                    xf[self.sl[f'X{n}_{hh[0]}{hh[1]}_{c}']] = lstsq @ C[i]
        for n in range(2, self.N + 1):
            if n % 2 == 0 and f'lam{n}' in sl_el:
                xf[self.sl[f'lam{n}']] = xf_el[sl_el[f'lam{n}']]
        return xf
