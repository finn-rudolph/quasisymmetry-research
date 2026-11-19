"""M7: PERIODIC smooth solver for the (W) closed-line near-axis tower (L2's branch: B0 varying along a closed
regular axis, lines close after one turn), with the curvature zeros handled analytically.

Same per-order algebraic scheme as tpsa_tower.py, but in th-periodic functions (Fourier/grid) and in the
"v-frame" (t, e_v, e_w) of the axis instead of the Frenet frame: e_v = v/|v| for the smooth non-vanishing normal
field v of L2 (kappa_vec = -sig' v/sig^3), so the signed curvature in this frame is
    kv = -sig' nu / sig^3      (nu = |v| = exp(eta) > 0), torsion-like twist tv (smooth, free),
and every quantity is smooth through the inflection points (zeros of sig'). Order 1 is then explicit and smooth:
    T_1 = cos z/sig, Pv_1 = cos z/nu (A = 1/nu), Pw_1 = q cos z - j1 nu/sig sin z.
The only divisions by sig' are in (a)_n and (e)_n (n >= 2); they are done as
    Div[F] = (F - a - b cos th) / sig',  a +- b = F(0), F(pi),  sig' = s1 sin(th) exp(h(th)),
with the pointwise conditions F(0) = F(pi) = 0 kept as residuals (L2's inflection-point conditions).
Axis closure is NOT imposed (a weaker problem: an obstruction found here holds a fortiori).
Normalisation: lam0 = 1, mean(sig) = 1, c_a = 1, c_b = 0; zeros of sig' at th = 0, pi (exactly 2 extrema of B0).
Residuals: th-dependent part of Phi_n (n = 2..N+1, z-harmonics <= n-2; planar: sine harmonics only),
pointwise numerators, and the periodicity of sig (mean of sig' = 0).
"""
import numpy as np
import jax
import jax.numpy as jnp
from tpsa_tower import zharm
jax.config.update("jax_enable_x64", True)


def dot(U, V):
    """U, V: Pf with leading axis 3 (vector) -> scalar Pf."""
    return Pf(jnp.sum(U.c * V.c, axis=0))


def cross(U, V):
    return Pf(jnp.cross(U.c, V.c, axis=0))


def vec(a, b, c):
    return Pf(jnp.stack(jnp.broadcast_arrays(a.c, b.c, c.c)))


class Pf:
    """periodic grid function, last axis = th."""
    __slots__ = ('c',)

    def __init__(self, c):
        self.c = c

    def __add__(a, b):
        return Pf(a.c + b.c)

    def __sub__(a, b):
        return Pf(a.c - b.c)

    def __neg__(a):
        return Pf(-a.c)

    def __mul__(a, b):
        return Pf(a.c * (b.c if isinstance(b, Pf) else b))

    __rmul__ = __mul__

    def __truediv__(a, b):
        return Pf(a.c / (b.c if isinstance(b, Pf) else b))

    def d(a):
        return Pf(PT.deriv(a.c))


class PT:
    kth = None

    @staticmethod
    def deriv(c):
        Nth = c.shape[-1]
        F = jnp.fft.rfft(c, axis=-1)
        return jnp.fft.irfft(F * (1j * PT.kth), n=Nth, axis=-1)


class PerTower:
    def __init__(self, N, M, Nth=None, Nz=None, planar=False):
        self.N, self.M = N, M
        self.Nth = Nth = Nth or 4 * M + 8
        self.Nz = Nz = Nz or (2 * (N + 3))
        self.planar = planar
        th = 2 * np.pi * (np.arange(Nth) + 0.5) / Nth
        self.th = th
        k = np.arange(Nth // 2 + 1).astype(float)
        k[-1] = 0.0 if Nth % 2 == 0 else k[-1]
        PT.kth = jnp.array(k)
        z = 2 * np.pi * np.arange(Nz) / Nz
        self.z = z
        kk = np.fft.fftfreq(Nz, 1.0 / Nz)
        if Nz % 2 == 0:
            kk[Nz // 2] = 0
        F = np.fft.fft(np.eye(Nz), axis=0)
        self.Dz = jnp.array(np.real(np.fft.ifft((1j * kk)[:, None] * F, axis=0)))
        self.cosz, self.sinz = jnp.array(np.cos(z)), jnp.array(np.sin(z))
        # Fourier synthesis of unknown functions (modes 0..M)
        Fs = [np.ones(Nth)]
        for m in range(1, M + 1):
            Fs += [np.cos(m * th), np.sin(m * th)]
        self.Fs = jnp.array(np.array(Fs).T)          # (Nth, 2M+1)
        # interpolation weights for values at th = 0 and pi (trig interpolation of grid data)
        def interp_w(t0):
            w = np.zeros(Nth)
            for j in range(Nth):
                e = np.zeros(Nth); e[j] = 1.0
                c = np.fft.rfft(e)
                kk_ = np.arange(len(c))
                fac = np.full(len(c), 2.0); fac[0] = 1.0
                if Nth % 2 == 0:
                    fac[-1] = 1.0
                w[j] = np.real(np.sum(fac * c * np.exp(1j * kk_ * t0))) / Nth
            return w
        self.w0, self.wpi = jnp.array(interp_w(0.0)), jnp.array(interp_w(np.pi))
        self.costh, self.sinth = jnp.array(np.cos(th)), jnp.array(np.sin(th))
        nf = 2 * M + 1
        lay = [('h', 2 * M), ('s1', 1), ('eta', nf), ('tau', nf), ('q', nf), ('j1', 1)]
        for n in range(2, N + 1):
            lay.append((f'f{n}', nf))
            if n % 2 == 0:
                lay.append((f'g{n}', nf))
            lay.append((f'c{n}', len(zharm(n, kmin=1))))
            if n % 2 == 1:
                lay.append((f'j{n}', 1))
            else:
                lay.append((f'P{n - 1}', 1)); lay.append((f'lam{n}', 1))
        self.lay = lay
        off = 0
        self.sl = {}
        for nm, sz in lay:
            self.sl[nm] = slice(off, off + sz); off += sz
        self.nfull = off
        self.Dinv = {}
        Dz = np.array(self.Dz)
        for n in range(2, N + 1):
            dom = zharm(n)
            cod = zharm(n + 1, kmax=n - 1)
            Mm = np.zeros((len(cod), len(dom)))
            for j, hh in enumerate(dom):
                Y = self.basis(hh)
                DY = n * np.sin(z) * Y + np.cos(z) * (Dz @ Y)
                Mm[:, j] = self.projnp(DY, cod)
            e = np.zeros(len(dom)); e[dom.index((n, 'c'))] = 1.0
            self.Dinv[n] = (jnp.array(np.linalg.inv(np.vstack([Mm, e]))[:, :len(cod)]), dom, cod)
        free = np.ones(self.nfull, bool)
        if planar:
            free[self.sl['tau']] = False; free[self.sl['q']] = False
            for n in range(2, N + 1):
                free[self.sl[f'f{n}']] = False
                for i, hh in enumerate(zharm(n, kmin=1)):
                    if hh[1] == 'c':
                        free[self.sl[f'c{n}'].start + i] = False
        self.free = free
        self.ifree = np.where(free)[0]
        self.nx = len(self.ifree)

    # z helpers
    def basis(self, hh):
        k, t = hh
        return np.cos(k * self.z) if t == 'c' else np.sin(k * self.z)

    def projnp(self, F, harms):
        return np.array([((1.0 if k == 0 else 2.0) / self.Nz) * np.sum(F * self.basis((k, t))) for k, t in harms])

    def Pmat(self, harms):
        return jnp.array(np.array([((1.0 if k == 0 else 2.0) / self.Nz) * self.basis((k, t)) for k, t in harms]))

    def Smat(self, harms):
        return jnp.array(np.array([self.basis(hh) for hh in harms]).T)

    def zf(self, a):
        return Pf(jnp.broadcast_to(a.c, (self.Nz, self.Nth)))

    def dz(self, F):
        return Pf(jnp.einsum('zy,yk->zk', self.Dz, F.c))

    def proj(self, F, harms):
        return Pf(jnp.einsum('hz,zk->hk', self.Pmat(harms), F.c))

    def synth(self, C, harms):
        return Pf(jnp.einsum('zh,hk->zk', self.Smat(harms), C.c))

    def const_field(self, vals, harms):
        F = jnp.einsum('zh,h->z', self.Smat(harms), vals)
        return Pf(jnp.broadcast_to(F[:, None], (self.Nz, self.Nth)))

    def zmul(self, F, g):
        return Pf(F.c * g[:, None])

    def dth(self, V):
        sk, st = self.sk.c, self.st.c
        v = V.c
        cpl = jnp.stack([-sk * v[1], sk * v[0] - st * v[2], st * v[1]])
        return Pf(PT.deriv(v) + cpl)

    def vdz(self, V):
        return Pf(jnp.einsum('zy,...yk->...zk', self.Dz, V.c))

    def Div(self, F, tag):
        """F / sig' with F(0), F(pi) recorded as pointwise residuals."""
        F0 = F.c @ self.w0
        Fp = F.c @ self.wpi
        a = 0.5 * (F0 + Fp); b = 0.5 * (F0 - Fp)
        G = F.c - a[..., None] - b[..., None] * self.costh
        self.pts.append((tag, jnp.stack([F0, Fp]).ravel()))
        return Pf(G / self.sigp_c)

    def full(self, xfree, xfixed=None):
        xf = jnp.zeros(self.nfull) if xfixed is None else jnp.asarray(xfixed)
        return xf.at[self.ifree].set(xfree)

    def fun(self, xf, nm):
        return Pf(self.Fs @ xf[self.sl[nm]])

    def build(self, xf):
        g = lambda nm: xf[self.sl[nm]]
        cz, sz = self.cosz, self.sinz
        self.pts = []
        hfun = Pf(self.Fs[:, 1:] @ g('h'))
        s1 = g('s1')[0]
        m = jnp.exp(hfun.c)
        sigp = s1 * self.sinth * m
        self.sigp_c = sigp
        mean_sp = jnp.mean(sigp)
        # sig = 1 + antiderivative of (sigp - mean)
        Fh = jnp.fft.rfft(sigp - mean_sp)
        kk = PT.kth
        anti = jnp.where(kk > 0, Fh / (1j * jnp.where(kk > 0, kk, 1.0)), 0.0)
        sig = Pf(1.0 + jnp.fft.irfft(anti, n=self.Nth))
        self.per_res = mean_sp
        nu = Pf(jnp.exp(self.Fs @ g('eta')))
        tau = self.fun(xf, 'tau')
        sigpf = Pf(sigp)
        kv = -(sigpf * nu) / (sig * sig * sig)
        self.sk, self.st = sig * kv, sig * tau
        one = Pf(jnp.ones(self.Nth))
        zero = self.zf(Pf(jnp.zeros(self.Nth)))
        isig = one / sig
        A = one / nu
        j1 = g('j1')[0]
        beta = (nu * isig) * (-j1)
        q = self.fun(xf, 'q')
        X1 = vec(self.zmul(self.zf(isig), cz), self.zmul(self.zf(A), cz),
                 self.zmul(self.zf(q), cz) + self.zmul(self.zf(beta), sz))
        X = [None, X1]
        Xt = [vec(self.zf(sig), zero, zero), self.dth(X1)]
        Xz = [None, self.vdz(X1)]
        lam = {0: 1.0}
        Pc = {}
        self.Afield = self.zf(A)
        info = {}
        for n in range(2, self.N + 1):
            Ln = None
            for a in range(1, n):
                t = dot(Xt[a], Xz[n - a])
                Ln = t if Ln is None else Ln + t
            hnm = zharm(n, kmin=1)
            Cn = self.const_field(g(f'c{n}'), hnm)
            rhs = (Cn - self.synth(self.proj(Ln, hnm), hnm)) / self.zf(sig)
            Rc = self.proj(rhs, hnm)
            anti, hh = [], []
            for i, (k, t) in enumerate(hnm):
                if t == 'c':
                    hh.append((k, 's')); anti.append(Rc.c[i] / k)
                else:
                    hh.append((k, 'c')); anti.append(-Rc.c[i] / k)
            Tn = self.synth(Pf(jnp.stack(anti)), hh)
            if n % 2 == 0:
                Tn = Tn + self.zf(self.fun(xf, f'g{n}'))
            Xn = vec(Tn, zero, zero)
            Xtn = self.dth(Xn)
            Erest = None
            for a in range(0, n + 1):
                U = Xtn if a == n else Xt[a]
                V = Xtn if n - a == n else Xt[n - a]
                t = dot(U, V)
                Erest = t if Erest is None else Erest + t
            # Pv_n = Erest / (2 sig^2 kv) = -sig Erest / (2 nu sig'), harmonic by harmonic
            Pvc = self.proj(Erest, hnm) * ((sig / nu) * (-0.5))
            Pv = self.synth(self.Div(Pvc, f'a{n}'), hnm)
            if n % 2 == 0:
                lam[n] = g(f'lam{n}')[0]
                Xn = vec(Tn, Pv, zero)
                Xtn = self.dth(Xn)
                Pc[n - 1] = g(f'P{n - 1}')[0]
                Q = self.Qmean(n - 1, X + [Xn], Xt + [Xtn], lam, Pc[n - 1])
                # Pv_n0 = -Q / (2 n sig^2 kv) = Q sig / (2 n nu sig')
                Pv0 = self.Div(Q * (sig / nu) * (0.5 / n), f'e{n - 1}')
                Pv = Pv + self.zf(Pv0)
            Xn = vec(Tn, Pv, zero)
            Xtn, Xzn = self.dth(Xn), self.vdz(Xn)
            Jr = self.jac(n, X + [Xn], Xt + [Xtn], Xz + [Xzn])
            Dinv, dom, cod = self.Dinv[n]
            Jc = self.proj(Jr, cod)
            if n % 2 == 1:
                Jc = Pf(Jc.c.at[0].add(-g(f'j{n}')[0]))
            info[f'Jtop{n}'] = self.proj(Jr, [(n + 1, 'c'), (n + 1, 's')])
            Jc = Jc / (sig * A)
            Pbc = Pf(jnp.einsum('dc,ck->dk', Dinv, Jc.c))
            Pb = self.synth(Pbc, dom) + self.zmul(self.zf(self.fun(xf, f'f{n}')), cz ** n)
            Xn = vec(Tn, Pv, Pb)
            X.append(Xn); Xt.append(self.dth(Xn)); Xz.append(self.vdz(Xn))
        return dict(X=X, Xt=Xt, Xz=Xz, lam=lam, P=Pc, sig=sig, nu=nu, tau=tau, kv=kv, A=A, info=info)

    def Emean(self, j, Xt):
        E = None
        for a in range(0, j + 1):
            t = dot(Xt[a], Xt[j - a])
            E = t if E is None else E + t
        return Pf(self.proj(E, [(0, 'c')]).c[0])

    def Gmean(self, m, X, Xt):
        G = None
        for a in range(1, m + 2):
            t = dot(X[a], Xt[m + 1 - a]) * float(a)
            G = t if G is None else G + t
        return Pf(self.proj(G, [(0, 'c')]).c[0])

    def Qmean(self, m, X, Xt, lam, Pm):
        E = {j: self.Emean(j, Xt) for j in range(0, m + 2)}
        G = {j: self.Gmean(j, X, Xt) for j in range(0, m + 1)}
        LE = {j: ssum([E[j - i] * lam[i] for i in range(0, j + 1) if i in lam]) for j in range(0, m + 2)}
        LG = {j: ssum([G[j - i] * lam[i] for i in range(0, j + 1) if i in lam]) for j in range(0, m + 1)}
        Q = None
        for i in range(0, m + 1):
            if i not in lam:
                continue
            t = LE[m + 1 - i] * (-lam[i] * (m + 1 - i)) + LG[m - i].d() * lam[i]
            Q = t if Q is None else Q + t
        return Pf(Q.c - Pm)

    def jac(self, n, X, Xt, Xz):
        J = None
        for a in range(0, n):
            for b in range(0, n - a):
                c = n - a - b
                if c < 1:
                    continue
                t = dot(X[a + 1], cross(Xt[b], Xz[c])) * float(a + 1)
                J = t if J is None else J + t
        return J

    def phi(self, n, X, Xt, Xz):
        out = None
        for m in range(1, n):
            t = self.dz(dot(X[m], Xt[n - m])) * float(m) - dot(Xt[m], Xz[n - m]) * float(n)
            out = t if out is None else out + t
        return out

    def phi_harms(self, n):
        hz = zharm(n, kmax=n - 2)
        if self.planar:
            hz = [hh for hh in hz if hh[1] == 's']
        return hz

    def residual(self, xfree, xfixed=None, nphi=None, wpt=1.0, parts=False):
        xf = self.full(xfree, xfixed)
        B = self.build(xf)
        X, Xt, Xz = B['X'], B['Xt'], B['Xz']
        res, groups = [], []
        top = self.N + 1 if nphi is None else nphi
        sc = 1.0 / np.sqrt(self.Nth)
        Mr = getattr(self, 'Mr', None)
        for n in range(2, top + 1):
            hz = self.phi_harms(n)
            if not hz:
                continue
            P = self.proj(self.phi(n, X, Xt, Xz), hz).c
            if Mr is None:
                r = (P - P.mean(-1, keepdims=True)).ravel() * sc
            else:   # Galerkin: Fourier modes 1..Mr of the th-dependent part
                F = jnp.fft.rfft(P, axis=-1)[:, 1:Mr + 1] * (2.0 / self.Nth)
                r = jnp.concatenate([F.real, F.imag], axis=-1).ravel()
            res.append(r); groups.append((f'phi{n}', int(r.shape[0])))
        for tag, v in self.pts:
            if self.planar:
                pass
            res.append(wpt * v); groups.append((f'pt_{tag}', int(v.shape[0])))
        res.append(jnp.atleast_1d(self.per_res) * 10.0); groups.append(('per', 1))
        r = jnp.concatenate(res)
        if parts:
            return r, groups, B
        return r


def ssum(lst):
    out = lst[0]
    for t in lst[1:]:
        out = out + t
    return out
