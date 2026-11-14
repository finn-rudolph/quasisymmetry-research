"""M7: local tower at an INFLECTION POINT of the axis (zero of sig' = B0'/lam0, where the curvature vanishes):
v-frame (e_v = v/|v|), signed curvature kv = -sig' nu/sig^3 with sig'(0) = 0, sig''(0) != 0. Same scheme as
tpsa_tower.py; the divisions by kv become divisions by s (after the unit w = sig'/s): the degree-0 coefficient of
each numerator must vanish (L2's pointwise conditions, kept as residuals) and the series is shifted down.
Slot 'kap' of the layout holds nu = |v|. Normalisation: lam0 = 1, sig(0) = 1, sig'(0) = 0 (inflection at s = 0).
"""
import numpy as np
import jax
import jax.numpy as jnp
from tpsa_tower import Tower, Ser, zharm, dot, cross, sum_ser


class InflTower(Tower):
    def __init__(self, N, K, Nz=None, planar=False):
        super().__init__(N, K, Nz=Nz, planar=planar)
        self.free[self.sl['sig'].start + 1] = False    # sig_1 = 0
        self.ifree = np.where(self.free)[0]
        self.nx = len(self.ifree)

    def sdiv(self, F, tag):
        self.pts.append((tag, F.c[..., 0]))
        c = jnp.concatenate([F.c[..., 1:], jnp.zeros(F.c.shape[:-1] + (1,))], axis=-1)
        return Ser(c, F.v - 1)

    def full(self, xfree, xfixed=None):
        xf = super().full(xfree, xfixed)
        return xf.at[self.sl['sig'].start + 1].set(0.0)

    def build(self, xf):
        """returns dict with X (list of frame vectors, fields), etc."""
        K = self.K
        g = lambda nm: xf[self.sl[nm]]
        ser = lambda nm: Ser(g(nm), K)
        sig, nu, tau = ser('sig'), ser('kap'), ser('tau')   # slot 'kap' holds nu = |v| here
        sigp = sig.d()
        kap = -(sigp * nu) / (sig * sig * sig)              # signed v-frame curvature, zero at s = 0
        self.sk, self.st = sig * kap, sig * tau
        # sig' = s w(s): w = (sig')/s  (sig_1 = 0 fixed)
        wc = jnp.concatenate([sigp.c[1:], jnp.zeros(1)])
        self.w = Ser(wc, sigp.v - 1)
        self.pts = []
        cz, sz = self.cosz, self.sinz
        one = Ser(jnp.zeros(self.K1).at[0].set(1.0), K)
        zero = self.zf(Ser(jnp.zeros(self.K1), K))
        isig = one / sig
        A = one / nu                                     # Pv_1 = A cos z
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
            # Pv = Erest/(2 sig^2 kv) = -sig Erest/(2 nu sig') = [-sig Erest/(2 nu w)] / s
            Pnc = self.proj(Erest, hnm) * ((sig / nu) * (-0.5)) / self.w
            Pn = self.synth(self.sdiv(Pnc, f'a{n}'), hnm)
            if n % 2 == 0:
                lam[n] = g(f'lam{n}')[0]
                Xn = [Tn, Pn, zero]
                Xtn = self.dth(Xn)
                Pc[n - 1] = g(f'P{n - 1}')[0]
                Q = self.Qmean(n - 1, X + [Xn], Xt + [Xtn], lam, Pc[n - 1], sig)
                Pn0 = self.sdiv(Q * (sig / nu) * (0.5 / n) / self.w, f'e{n - 1}')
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


    def residual(self, xfree, xfixed=None, nphi=None, parts=False):
        r, groups, B = Tower.residual(self, xfree, xfixed, nphi=nphi, parts=True)
        res = [r]
        for tag, v in self.pts:
            v = v.ravel()
            res.append(v); groups.append((f'pt_{tag}', int(v.shape[0]), 0))
        r = jnp.concatenate(res)
        if parts:
            return r, groups, B
        return r
