"""M7: local near-axis tower of (W)-quasisymmetric MHS equilibria with closed toroidal lines (L2's branch:
B0 varying along a regular axis), in truncated power series in s = th - th0 at a generic axis point.

Closed-line coordinates (L2, closed_line_near_axis.md Sec. 1): X(r,th,z) = r0(th) + sum_n r^n X_n(th,z),
B = lam(r) X_th, (W) gauge E = |X_th|^2 = E(r,th). Equations (a) d_z E = 0, (b) d_th g_thz = 0,
(c) d_th Jac = 0 (gauge: non-mean z-harmonics of Jac = 0), (d') d_th d_z g_rth = 0, (e) z-mean radial balance.
Frenet frame (t,n,b) of the axis, dth t = sk n, dth n = -sk t + st b, dth b = -st n (sk = sig kap, st = sig tau),
sig = |r0'|. X_n = T_n t + Pn_n n + Pb_n b. Per order n (all ALGEBRAIC, pointwise in th):
  (b)  sig dz T_n + L_n = C_n(z) (constants c_nk)          -> T_n, non-mean harmonics;  T_n,0 = g_n free (n even)
  (a)  E^(n) = E_rest - 2 sig^2 kap Pn_n, non-mean = 0     -> Pn_n non-mean
  (e)  Q^(n-1) = Q_rest + 2 n sig^2 kap Pn_n,0 = 0 (n even) -> Pn_n,0  (constants P_{n-1}, lam_n)
  (c)  Jac^(n) = J_rest - sig A D[Pb_n], D[Y] = n sin z Y + cos z Y_z, ker D = cos^n z
                                                             -> Pb_n = particular + f_n cos^n z  (f_n free)
Order 1: T_1 = cos z/sig (c_a = 1, c_b = 0), Pn_1 = A cos z, A = (1/sig)'/(sig kap), Pb_1 = q cos z + beta sin z,
beta = -j1/(sig A); q = f_1 free.
Conditions: Phi_n = sum_{m=1}^{n-1} [m dz(X_m . dth X_{n-m}) - n dth X_m . dz X_{n-m}] independent of th,
harmonics k <= n-2 (top harmonic k = n vanishes identically).
Normalisation: lam0 = 1 (th scale), sig(th0) = 1 (space scale), c_a = 1 (r scale), c_b = 0 (z rotation).
"""
import numpy as np
import jax
import jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


def zharm(n, kmax=None, kmin=0):
    kmax = n if kmax is None else kmax
    out = []
    for k in range(n % 2, kmax + 1, 2):
        if k < kmin:
            continue
        out.append((k, 'c'))
        if k > 0:
            out.append((k, 's'))
    return out


class Ser:
    """truncated power series in s (last axis), valid up to degree v."""
    __slots__ = ('c', 'v')

    def __init__(self, c, v):
        self.c, self.v = c, v

    def __add__(a, b):
        if isinstance(b, Ser):
            return Ser(a.c + b.c, min(a.v, b.v))
        raise TypeError

    def __sub__(a, b):
        if isinstance(b, Ser):
            return Ser(a.c - b.c, min(a.v, b.v))
        raise TypeError

    def __neg__(a):
        return Ser(-a.c, a.v)

    def __mul__(a, b):
        if isinstance(b, Ser):
            return Ser(TP.conv(a.c, b.c), min(a.v, b.v))
        return Ser(a.c * b, a.v)

    __rmul__ = __mul__

    def __truediv__(a, b):
        if isinstance(b, Ser):
            return a * b.inv()
        return Ser(a.c / b, a.v)

    def inv(a):
        K1 = a.c.shape[-1]
        x = Ser(jnp.zeros_like(a.c).at[..., 0].set(1.0 / a.c[..., 0]), a.v)
        m = 1
        while m < K1:
            x = Ser(TP.conv(x.c, 2.0 * TP.e0(a.c) - TP.conv(a.c, x.c)), a.v)
            m *= 2
        return x

    def d(a):
        K1 = a.c.shape[-1]
        c = jnp.concatenate([a.c[..., 1:] * jnp.arange(1, K1), jnp.zeros(a.c.shape[:-1] + (1,))], axis=-1)
        return Ser(c, a.v - 1)


class TP:
    IDX = None

    @staticmethod
    def setup(K):
        K1 = K + 1
        k = np.arange(K1)
        idx = k[:, None] - k[None, :]
        idx[idx < 0] = K1
        TP.IDX = idx

    @staticmethod
    def conv(a, b):
        if a.size > b.size:
            a, b = b, a
        return _conv(a, b)

    @staticmethod
    def e0(c):
        return jnp.zeros_like(c).at[..., 0].set(1.0)


@jax.jit
def _conv(a, b):
    K1 = a.shape[-1]
    k = np.arange(K1)
    idx = k[:, None] - k[None, :]
    idx[idx < 0] = K1
    apad = jnp.concatenate([a, jnp.zeros(a.shape[:-1] + (1,))], axis=-1)
    Ta = apad[..., idx]
    return jnp.einsum('...ki,...i->...k', Ta, b)


def dot(U, V):
    return U[0] * V[0] + U[1] * V[1] + U[2] * V[2]


def cross(U, V):
    return [U[1] * V[2] - U[2] * V[1], U[2] * V[0] - U[0] * V[2], U[0] * V[1] - U[1] * V[0]]


class Tower:
    def __init__(self, N, K, Nz=None, planar=False):
        """compute X_1..X_N, impose Phi_2..Phi_{N+1}; Taylor degree K."""
        self.N, self.K, self.K1 = N, K, K + 1
        self.planar = planar
        TP.setup(K)
        self.Nz = Nz or (2 * (N + 3))
        Nz = self.Nz
        z = 2 * np.pi * np.arange(Nz) / Nz
        self.z = z
        kk = np.fft.fftfreq(Nz, 1.0 / Nz)
        F = np.fft.fft(np.eye(Nz), axis=0)
        Dz = np.real(np.fft.ifft((1j * kk)[:, None] * F, axis=0))
        if Nz % 2 == 0:  # remove Nyquist
            kk2 = kk.copy(); kk2[Nz // 2] = 0
            Dz = np.real(np.fft.ifft((1j * kk2)[:, None] * F, axis=0))
        self.Dz = jnp.array(Dz)
        self.cosz, self.sinz = jnp.array(np.cos(z)), jnp.array(np.sin(z))
        # layout of unknowns
        lay = [('sig', K1m := self.K1), ('kap', K1m), ('tau', K1m), ('q', K1m), ('j1', 1)]
        for n in range(2, N + 1):
            lay.append((f'f{n}', K1m))
            if n % 2 == 0:
                lay.append((f'g{n}', K1m))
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
        # D operator pseudo-inverses
        self.Dinv = {}
        for n in range(2, N + 1):
            dom = zharm(n)
            cod = zharm(n + 1, kmax=n - 1)
            M = np.zeros((len(cod), len(dom)))
            for j, h in enumerate(dom):
                Y = self.basis(h)
                DY = n * np.sin(z) * Y + np.cos(z) * (Dz @ Y)
                M[:, j] = self.projnp(DY, cod)
            e = np.zeros(len(dom)); e[dom.index((n, 'c'))] = 1.0
            Ma = np.vstack([M, e])
            self.Dinv[n] = (jnp.array(np.linalg.inv(Ma)[:, :len(cod)]), dom, cod)
        # free mask
        free = np.ones(self.nfull, bool)
        free[self.sl['sig'].start] = False      # sig_0 = 1
        if planar:
            free[self.sl['tau']] = False; free[self.sl['q']] = False
            for n in range(2, N + 1):
                free[self.sl[f'f{n}']] = False
                hz = zharm(n, kmin=1)
                for i, h in enumerate(hz):
                    if h[1] == 'c':
                        free[self.sl[f'c{n}'].start + i] = False
        self.free = free
        self.ifree = np.where(free)[0]
        self.nx = len(self.ifree)

    # ---- z helpers (numpy)
    def basis(self, h):
        k, t = h
        return np.cos(k * self.z) if t == 'c' else np.sin(k * self.z)

    def projnp(self, F, harms):
        out = []
        for k, t in harms:
            w = (1.0 if k == 0 else 2.0) / self.Nz
            out.append(w * np.sum(F * self.basis((k, t))))
        return np.array(out)

    def Pmat(self, harms):
        return jnp.array(np.array([((1.0 if k == 0 else 2.0) / self.Nz) * self.basis((k, t)) for k, t in harms]))

    def Smat(self, harms):
        return jnp.array(np.array([self.basis(h) for h in harms]).T)

    # ---- field helpers
    def zf(self, a):
        """series (K1,) -> field (Nz, K1)."""
        return Ser(jnp.broadcast_to(a.c, (self.Nz, self.K1)), a.v)

    def dz(self, F):
        return Ser(jnp.einsum('zy,yk->zk', self.Dz, F.c), F.v)

    def proj(self, F, harms):
        return Ser(jnp.einsum('hz,zk->hk', self.Pmat(harms), F.c), F.v)

    def synth(self, C, harms):
        return Ser(jnp.einsum('zh,hk->zk', self.Smat(harms), C.c), C.v)

    def const_field(self, vals, harms):
        """sum_h vals_h basis_h(z) at degree 0."""
        F = jnp.einsum('zh,h->z', self.Smat(harms), vals)
        c = jnp.zeros((self.Nz, self.K1)).at[:, 0].set(F)
        return Ser(c, self.K)

    def zmul(self, F, g):
        """field times fixed function of z (array Nz)."""
        return Ser(F.c * g[:, None], F.v)

    def dth(self, V):
        sk, st = self.sk, self.st
        return [V[0].d() - sk * V[1], V[1].d() + sk * V[0] - st * V[2], V[2].d() + st * V[1]]

    def vdz(self, V):
        return [self.dz(c) for c in V]

    # ---- unpack
    def full(self, xfree, xfixed=None):
        xf = jnp.zeros(self.nfull) if xfixed is None else jnp.asarray(xfixed)
        xf = xf.at[self.sl['sig'].start].set(1.0)
        return xf.at[self.ifree].set(xfree)

    def build(self, xf):
        """returns dict with X (list of frame vectors, fields), etc."""
        K = self.K
        g = lambda nm: xf[self.sl[nm]]
        ser = lambda nm: Ser(g(nm), K)
        sig, kap, tau = ser('sig'), ser('kap'), ser('tau')
        self.sk, self.st = sig * kap, sig * tau
        cz, sz = self.cosz, self.sinz
        one = Ser(jnp.zeros(self.K1).at[0].set(1.0), K)
        zero = self.zf(Ser(jnp.zeros(self.K1), K))
        isig = one / sig
        A = isig.d() / (sig * kap)                       # Pn_1 = A cos z
        j1 = g('j1')[0]
        beta = Ser(jnp.zeros(self.K1).at[0].set(-j1), K) / (sig * A)
        q = ser('q')
        X1 = [self.zmul(self.zf(isig), cz), self.zmul(self.zf(A), cz),
              self.zmul(self.zf(q), cz) + self.zmul(self.zf(beta), sz)]
        X = [None, X1]
        Xt0 = [self.zf(sig), zero, zero]
        Xt = [Xt0, self.dth(X1)]
        Xz = [None, self.vdz(X1)]
        lam = {0: 1.0}
        Pc = {}
        self.Afield = self.zf(A)
        info = {}
        for n in range(2, self.N + 1):
            # (b): T_n
            Ln = None
            for a in range(1, n):
                t = dot(Xt[a], Xz[n - a])
                Ln = t if Ln is None else Ln + t
            hnm = zharm(n, kmin=1)
            Cn = self.const_field(g(f'c{n}'), hnm)
            rhs = Cn - self.synth(self.proj(Ln, hnm), hnm)
            rhs = rhs / self.zf(sig)
            # z-antiderivative on non-mean harmonics
            Rc = self.proj(rhs, hnm)
            anti = []
            for i, (k, t) in enumerate(hnm):
                anti.append(((k, 's'), Rc.c[i] / k) if t == 'c' else ((k, 'c'), -Rc.c[i] / k))
            hh = [a_[0] for a_ in anti]
            Tn = self.synth(Ser(jnp.stack([a_[1] for a_ in anti]), Rc.v), hh)
            if n % 2 == 0:
                Tn = Tn + self.zf(ser(f'g{n}'))
            # (a): Pn_n non-mean
            Xn = [Tn, zero, zero]
            Xtn = self.dth(Xn)
            Erest = None
            for a in range(0, n + 1):
                U = Xtn if a == n else Xt[a]
                V = Xtn if n - a == n else Xt[n - a]
                t = dot(U, V)
                Erest = t if Erest is None else Erest + t
            den = self.zf(Ser(2.0 * (sig * sig * kap).c, K))
            Pn = self.synth(self.proj(Erest, hnm), hnm) / den
            if n % 2 == 0:
                lam[n] = g(f'lam{n}')[0]
                Xn = [Tn, Pn, zero]
                Xtn = self.dth(Xn)
                Pc[n - 1] = g(f'P{n - 1}')[0]
                Q = self.Qmean(n - 1, X + [Xn], Xt + [Xtn], lam, Pc[n - 1], sig)
                Pn0 = -Q / Ser(2.0 * n * (sig * sig * kap).c, K)
                Pn = Pn + self.zf(Pn0)
            # (c): Pb_n
            Xn = [Tn, Pn, zero]
            Xtn, Xzn = self.dth(Xn), self.vdz(Xn)
            Jr = self.jac(n, X + [Xn], Xt + [Xtn], Xz + [Xzn])
            Dinv, dom, cod = self.Dinv[n]
            Jc = self.proj(Jr, cod)
            if n % 2 == 1:
                Jc = Ser(Jc.c.at[0, 0].add(-g(f'j{n}')[0]), Jc.v)
            info[f'Jtop{n}'] = self.proj(Jr, [(n + 1, 'c'), (n + 1, 's')])
            # D[Pb] = Jc / (sig A); A depends on th only -> divide coefficientwise
            Jc = Ser(Jc.c, Jc.v) / Ser(jnp.broadcast_to((sig * A).c, Jc.c.shape), min(sig.v, A.v))
            Pbc = Ser(jnp.einsum('dc,ck->dk', Dinv, Jc.c), Jc.v)
            Pb = self.synth(Pbc, dom) + self.zmul(self.zf(ser(f'f{n}')), cz ** n)
            Xn = [Tn, Pn, Pb]
            X.append(Xn); Xt.append(self.dth(Xn)); Xz.append(self.vdz(Xn))
        return dict(X=X, Xt=Xt, Xz=Xz, lam=lam, P=Pc, sig=sig, kap=kap, tau=tau, A=A, info=info)

    def Emean(self, j, Xt):
        if j == 0:
            return self.proj(dot(Xt[0], Xt[0]), [(0, 'c')])
        E = None
        for a in range(0, j + 1):
            t = dot(Xt[a], Xt[j - a])
            E = t if E is None else E + t
        return self.proj(E, [(0, 'c')])

    def Gmean(self, m, X, Xt):
        G = None
        for a in range(1, m + 2):
            t = dot(X[a], Xt[m + 1 - a]) * float(a)
            G = t if G is None else G + t
        return self.proj(G, [(0, 'c')])

    def Qmean(self, m, X, Xt, lam, Pm, sig):
        """z-mean of Q^(m) = -lam d_r(lam E) + lam d_th(lam g_rth) - p' at order r^m (series in s, shape (K1,))."""
        E = {j: self.Emean(j, Xt) for j in range(0, m + 2)}
        G = {j: self.Gmean(j, X, Xt) for j in range(0, m + 1)}
        LE = {j: sum_ser([E[j - i] * lam[i] for i in range(0, j + 1) if i in lam]) for j in range(0, m + 2)}
        LG = {j: sum_ser([G[j - i] * lam[i] for i in range(0, j + 1) if i in lam]) for j in range(0, m + 1)}
        Q = None
        for i in range(0, m + 1):
            if i not in lam:
                continue
            t = LE[m + 1 - i] * (-lam[i] * (m + 1 - i)) + LG[m - i].d() * lam[i]
            Q = t if Q is None else Q + t
        Q = Ser(Q.c[0], Q.v)
        Q = Ser(Q.c.at[0].add(-Pm), Q.v)
        return Q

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
            hz = [h for h in hz if h[1] == 's']
        return hz

    def residual(self, xfree, xfixed=None, nphi=None, parts=False):
        xf = self.full(xfree, xfixed)
        B = self.build(xf)
        X, Xt, Xz = B['X'], B['Xt'], B['Xz']
        res, groups = [], []
        top = self.N + 1 if nphi is None else nphi
        for n in range(2, top + 1):
            hz = self.phi_harms(n)
            if not hz:
                continue
            P = self.proj(self.phi(n, X, Xt, Xz), hz)
            r = P.c[:, 1:P.v + 1].ravel()
            res.append(r); groups.append((f'phi{n}', int(r.shape[0]), P.v))
        r = jnp.concatenate(res)
        if parts:
            return r, groups, B
        return r


def sum_ser(lst):
    out = lst[0]
    for t in lst[1:]:
        out = out + t
    return out
