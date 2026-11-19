"""M40 engine: invariant stage-L jets at an axis-type point and the LINEARISED ODD SYSTEM at them, exact mod p.

Derived from M32's gx7_export_sym.py (same linear algebra: M16's jet library swarm/M16/vj.py through M21's gen21;
same parity-adapted kernel bases, so the kernel coordinates e<L>_<i>, o<L>_<i> are M32's).  Differences:
  * first order in the odd directions only: every Taylor coefficient is carried as (X0, X1), X0 a polynomial in the
    EVEN kernel coordinates (and parameters), X1 a linear form in the odd directions (odd kernel coordinates, dP = 'Pp',
    du11 = 'q11') with such coefficients.  Products odd x odd are dropped.  So the output is exactly
        inv  = the even conditions on the invariant locus            (M32: even equations at o = P = u11 = 0)
        odd  = the linear parts of the odd conditions                (rows of M32's linearised odd system)
  * the second jet of symmetric type, (T, u12, u21) = (-h, h - g/2, 2s - h + g/2), may be affine in named parameters
    (a line or plane in (h, g, s)); the kernel bases depend on the 1-jet only, so nothing else changes.
  * the level-3 Taylor coefficients of u are exported (q = d_xx u_z(0) = 2 [x^2] u_z, u_y''(0) = 2 [x^2] u_y,
    d_xz u_x(0) = [xz] u_x).

Second jet (normal form, kappa = 1):  u(0) = B(0) = e_z,
    Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]],    grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]].
Half-turn sigma about e_x: (chi, u) -> (-chi o sigma, -sigma_* u); P, u11 odd; T, u12, u21 even.

Use:  M = Model(p, LTOP=9);  B = M.build(h, g, s, params={'tt': (dh, dg, ds)});  M.validate(B)
"""
import sys, os, time
from fractions import Fraction
from math import comb
import numpy as np
from flint import nmod_mpoly_ctx, Ordering
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', 'M21'))
import gen21 as _g21          # lib21 helpers and M16's vj (Stage, rref, nullspace, inv, hom, deg_part, lap)
Stage, rref, nullspace, inv, hom, deg_part, lap = _g21.Stage, _g21.rref, _g21.nullspace, _g21.inv, _g21.hom, _g21.deg_part, _g21.lap


def modp(x, p):
    fr = Fraction(x)
    return fr.numerator % p * pow(fr.denominator % p, -1, p) % p


class Model:
    def __init__(self, p, LTOP=9, verbose=True):
        t00 = time.time()
        self.p, self.LTOP = p, LTOP
        S = self.S = Stage(LTOP, p)
        R = self.R = S.R
        self.lev, self.rlev = S.collev, S.rowlev
        self.nunk = S.nunk
        lev, rlev = self.lev, self.rlev
        self.colsL = {L: np.nonzero(lev == L)[0] for L in range(1, LTOP + 1)}
        self.rowsL = {L: np.nonzero(rlev == L)[0] for L in range(1, LTOP + 1)}
        is_chi = np.array([c[0] == 'chi' for c in S.cols])
        self.chi_idx = np.nonzero(is_chi)[0]
        self.u_idx = np.nonzero(~is_chi)[0]
        Hb, hdeg, free = R.harmonic_basis()
        sgn = np.zeros(self.nunk, dtype=np.int64)
        for i, c in enumerate(S.cols):
            if c[0] == 'chi':
                m = free[c[2]]
                sgn[i] = -(-1) ** (m[1] + m[2])
            else:
                m = R.mons[c[3]]
                sgn[i] = (-(-1) ** (m[1] + m[2])) if c[2] == 0 else ((-1) ** (m[1] + m[2]))
        self.sgn = sgn
        # the second jet is affine in (P, T, u11, u12, u21)
        self.X2_0 = self.jet2(0, 0, 0, 0, 0)
        self.dP = (self.jet2(1, 0, 0, 0, 0) - self.X2_0) % p
        self.dT = (self.jet2(0, 1, 0, 0, 0) - self.X2_0) % p
        self.d11 = (self.jet2(0, 0, 1, 0, 0) - self.X2_0) % p
        self.d12 = (self.jet2(0, 0, 0, 1, 0) - self.X2_0) % p
        self.d21 = (self.jet2(0, 0, 0, 0, 1) - self.X2_0) % p
        Xt = (self.X2_0 + 3 * self.dP + 5 * self.dT + 7 * self.d11 + 11 * self.d12 + 13 * self.d21) % p
        assert not np.any(S.residual(Xt)[rlev <= 2] % p)
        assert not np.any((Xt - self.jet2(3, 5, 7, 11, 13)) % p)
        rng = np.random.default_rng(3)
        Xr = rng.integers(0, p, self.nunk); Xr[lev == 1] = self.X2_0[lev == 1]
        r1 = S.residual(Xr) % p; r2 = S.residual((sgn * Xr) % p) % p
        assert np.all((r1 == r2) | (r1 == (-r2) % p)), 'system not sigma-equivariant in this basis'
        # parity of the rows (equations): +1 if the residual is unchanged under sigma, -1 if it changes sign
        rs = np.zeros(S.neq, dtype=np.int64)
        for _ in range(3):
            Xr = rng.integers(0, p, self.nunk); Xr[lev == 1] = self.X2_0[lev == 1]
            r1 = S.residual(Xr) % p; r2 = S.residual((sgn * Xr) % p) % p
            rs[(r1 == r2) & (r1 != 0)] = 1
            rs[(r1 == (-r2) % p) & (r1 != 0) & (r1 != r2)] = -1
        self.rowsgn = rs
        J0 = S.jacobian(np.zeros(self.nunk, dtype=np.int64))
        self.Jb2 = S.jacobian(self.X2_0)
        self.Hc = {}
        for j in self.chi_idx:
            if lev[j] > LTOP - 1:
                continue
            e = np.zeros(self.nunk, dtype=np.int64); e[j] = 1
            self.Hc[int(j)] = (S.jacobian(e) - J0) % p
        self.u_by_lev = {L: np.array([k for k in self.u_idx if lev[k] == L]) for L in range(1, LTOP + 1)}
        self.chi_by_lev = {L: np.array([j for j in self.chi_idx if lev[j] == L]) for L in range(1, LTOP + 1)}
        self.LA = {}
        self.enames, self.onames = [], []
        for L in range(3, LTOP):
            cols, rows = self.colsL[L], self.rowsL[L]
            Sig = self.Jb2[np.ix_(rows, cols)] % p
            _, pc = rref(Sig, p); pc = np.array(pc, dtype=int)
            pr = self._indep_rows(Sig[:, pc])
            Spp_inv = self._matinv(Sig[np.ix_(pr, pc)])
            sg = sgn[cols]
            ip = np.nonzero(sg == 1)[0]; im = np.nonzero(sg == -1)[0]
            Np_ = nullspace(Sig[:, ip], p); Nm_ = nullspace(Sig[:, im], p)
            Kp = np.zeros((len(cols), Np_.shape[1]), dtype=np.int64); Kp[ip] = Np_
            Km = np.zeros((len(cols), Nm_.shape[1]), dtype=np.int64); Km[im] = Nm_
            assert Kp.shape[1] + Km.shape[1] == L + 5, (L, Kp.shape, Km.shape)
            Cn, par, mons = self._ccal_matrix(L + 1)
            self.LA[L] = dict(cols=cols, rows=rows, pc=pc, pr=pr, Spp_inv=Spp_inv, Kp=Kp, Km=Km,
                              ne=Kp.shape[1], no=Km.shape[1], Ccal_next=Cn, par_next=par, mons_next=mons)
            self.enames += ['e%d_%d' % (L, i) for i in range(Kp.shape[1])]
            self.onames += ['o%d_%d' % (L, i) for i in range(Km.shape[1])]
        self.onames_all = self.onames + ['Pp', 'q11']
        if verbose:
            print('Model p=%d L=%d: %d unknowns, %d even + %d odd kernel coordinates (%.1fs)'
                  % (p, LTOP, self.nunk, len(self.enames), len(self.onames), time.time() - t00), flush=True)

    # ------------------------------------------------------------------ helpers
    def jet2(self, Pv, Tv, u11, u12, u21):
        R, S, p = self.R, self.S, self.p
        chi = R.zero(); u = [R.zero() for _ in range(3)]
        E1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        Hm = [[-Pv, -Tv, 1], [-Tv, Pv, 0], [1, 0, 0]]
        Um = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]
        chi[R.idx[(0, 0, 1)]] = 1; u[2][0] = 1
        for i in range(3):
            for j in range(3):
                u[i][R.idx[E1[j]]] = Um[i][j] % p
                e = tuple(E1[i][k] + E1[j][k] for k in range(3))
                chi[R.idx[e]] = (chi[R.idx[e]] + Hm[i][j] * inv(2, p)) % p
        return S.pack(chi, u)

    def _ccal_matrix(self, L):
        """level-L equation values -> [Delta(B0.grad e_dot + B0.e_br)]_(L-4) (M18 Lemma 1); parity and monomial of each"""
        S, R, p = self.S, self.R, self.p
        chi, u = S.fields(self.X2_0)
        B0 = [int(R.d(chi, k)[0]) for k in range(3)]
        rows = self.rowsL[L]
        M = np.zeros((comb(L - 2, 2), len(rows)), dtype=np.int64)
        for c, i in enumerate(rows):
            nm, _, comp, m = S.rows[i]
            ser = R.zero()
            if nm == 'dot':
                ed = R.zero(); ed[m] = 1
                ser = R.red(sum(B0[k] * R.d(ed, k) for k in range(3)))
            elif nm == 'br':
                ser[m] = B0[comp]
            else:
                continue
            M[:, c] = deg_part(R, lap(R, ser), L - 4)
        mons = list(hom(L - 4))
        par = ['even' if (m[1] + m[2]) % 2 == 1 else 'odd' for m in mons]
        return M % p, par, mons

    def _matinv(self, Am):
        p = self.p
        n_ = Am.shape[0]
        Rr, piv = rref(np.hstack([Am % p, np.eye(n_, dtype=np.int64)]), p)
        assert piv[:n_] == list(range(n_)), 'singular'
        return Rr[:, n_:]

    def _indep_rows(self, Am):
        _, piv = rref(Am.T.copy() % self.p, self.p)
        return np.array(piv, dtype=int)

    def second_jet(self, h, g, s):
        """(T, u12, u21) mod p of the symmetric-type second jet over (h, g, s)"""
        h, g, s = Fraction(h), Fraction(g), Fraction(s)
        p = self.p
        return modp(-h, p), modp(h - g / 2, p), modp(2 * s - h + g / 2, p)

    # ------------------------------------------------------------------ the polynomial model
    def build(self, h, g, s, params=None, verbose=True, extra_vars=()):
        """params: {name: (dh, dg, ds)}: (h, g, s) = (h, g, s)_base + sum name * (dh, dg, ds).
        Returns a dict: ctx, names (even kernel coordinates + parameters), inv [(stage, monomial, poly)],
        odd [(stage, monomial, {odd direction: poly})], X0, X1 (the jet), extras."""
        t00 = time.time()
        p, LTOP, S, R = self.p, self.LTOP, self.S, self.R
        lev, sgn = self.lev, self.sgn
        params = dict(params or {})
        names = self.enames + list(params) + list(extra_vars)      # extra_vars: unused by the model (saturation variables)
        ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
        gens = dict(zip(names, ctx.gens()))
        ZERO = ctx.from_dict({})
        nv = len(names)

        def const(c):
            c = int(c) % p
            return ctx.from_dict({(0,) * nv: c}) if c else ZERO

        def lincomb(coefs, polys):
            out = ZERO
            for c, f in zip(coefs, polys):
                c = int(c)
                if c and not f.is_zero():
                    out = out + c * f
            return out

        def lincomb1(coefs, dicts):
            out = {}
            for c, d in zip(coefs, dicts):
                c = int(c)
                if not c or not d:
                    continue
                for n, f in d.items():
                    v = out.get(n, ZERO) + c * f
                    if v.is_zero():
                        out.pop(n, None)
                    else:
                        out[n] = v
            return out

        def add1(dst, d, fac=None):
            for n, f in d.items():
                v = dst.get(n, ZERO) + (f if fac is None else fac * f)
                if v.is_zero():
                    dst.pop(n, None)
                else:
                    dst[n] = v

        def vec2(hh, gg, ss):          # second jet as a vector of unknowns, affine in (h, g, s)
            T_, u12_, u21_ = self.second_jet(hh, gg, ss)
            return (self.X2_0 + T_ * self.dT + u12_ * self.d12 + u21_ * self.d21) % p

        base = vec2(h, g, s)
        zero2 = vec2(0, 0, 0)
        X0 = [ZERO] * self.nunk
        X1 = [dict() for _ in range(self.nunk)]
        dirs = {n: (vec2(*d) - zero2) % p for n, d in params.items()}
        for i in range(self.nunk):
            if lev[i] <= 2:
                f = const(base[i])
                for n in params:
                    if dirs[n][i]:
                        f = f + int(dirs[n][i]) * gens[n]
                X0[i] = f
                d = {}
                if self.dP[i]:
                    d['Pp'] = const(self.dP[i])
                if self.d11[i]:
                    d['q11'] = const(self.d11[i])
                X1[i] = d
        for i in range(self.nunk):     # parity sanity at levels <= 2
            if lev[i] <= 2:
                assert (sgn[i] == 1 or X0[i].is_zero()) and (sgn[i] == -1 or not X1[i]), i

        def bilin(G, L):
            """sum over (chi_l, u_m), l + m = L + 1, 2 <= l, m <= L - 1 present, of G . d^2 F_L / d chi d u; to first odd order"""
            rows = self.rowsL[L]
            nout = G.shape[0]
            out0 = [ZERO] * nout
            out1 = [dict() for _ in range(nout)]
            for l in range(2, L):
                m = L + 1 - l
                if m < 2 or m > L - 1:
                    continue
                ks = self.u_by_lev[m]
                ke = np.array([i for i, k in enumerate(ks) if sgn[k] == 1], dtype=int)
                ko = np.array([i for i, k in enumerate(ks) if sgn[k] == -1], dtype=int)
                X0e = [X0[ks[i]] for i in ke]
                X1o = [X1[ks[i]] for i in ko]
                for j in self.chi_by_lev[l]:
                    j = int(j)
                    if sgn[j] == 1:
                        Xj = X0[j]
                        if Xj.is_zero():
                            continue
                        C = G @ self.Hc[j][np.ix_(rows, ks)] % p
                        for r_ in np.nonzero(np.any(C, axis=1))[0]:
                            y0 = lincomb(C[r_, ke], X0e)
                            if not y0.is_zero():
                                out0[r_] = out0[r_] + Xj * y0
                            y1 = lincomb1(C[r_, ko], X1o)
                            if y1:
                                add1(out1[r_], y1, Xj)
                    else:
                        X1j = X1[j]
                        if not X1j:
                            continue
                        C = G @ self.Hc[j][np.ix_(rows, ks)] % p
                        Ce = C[:, ke]
                        for r_ in np.nonzero(np.any(Ce, axis=1))[0]:
                            y0 = lincomb(Ce[r_], X0e)
                            if not y0.is_zero():
                                add1(out1[r_], X1j, y0)
            return out0, out1

        inv_eqs, odd_eqs = [], []
        RALL = {}
        for L in range(3, LTOP):
            la = self.LA[L]
            t0 = time.time()
            G = (-la['Spp_inv']) % p
            Gfull = np.zeros((len(la['pc']), len(la['rows'])), dtype=np.int64); Gfull[:, la['pr']] = G
            part0, part1 = bilin(Gfull, L)
            for i in la['cols']:
                X0[i] = ZERO; X1[i] = dict()
            for c, f0, f1 in zip(la['pc'], part0, part1):
                X0[la['cols'][c]] = f0; X1[la['cols'][c]] = f1
            ev = [gens['e%d_%d' % (L, i)] for i in range(la['ne'])]
            on = ['o%d_%d' % (L, i) for i in range(la['no'])]
            for c, i in enumerate(la['cols']):
                rowp, rowm = la['Kp'][c], la['Km'][c]
                if np.any(rowp):
                    X0[i] = X0[i] + lincomb(rowp, ev)
                if np.any(rowm):
                    for cc, nme in zip(rowm, on):
                        if cc:
                            add1(X1[i], {nme: const(cc)})
            r0, r1 = bilin(la['Ccal_next'], L + 1)
            RALL[L + 1] = (r0, r1)
            for f0, f1, par, mon in zip(r0, r1, la['par_next'], la['mons_next']):
                if par == 'even':
                    assert not f1, 'even condition with an odd linear part'
                    if not f0.is_zero():
                        inv_eqs.append((L + 1, mon, f0))
                else:
                    assert f0.is_zero(), 'odd condition does not vanish on the invariant locus'
                    if f1:
                        odd_eqs.append((L + 1, mon, f1))
            if verbose:
                print('  level %d built; stage %d: even %d (max terms %d), odd %d (max terms %d) (%.1fs)'
                      % (L, L + 1, sum(1 for e in inv_eqs if e[0] == L + 1),
                         max([len(e[2]) for e in inv_eqs if e[0] == L + 1] + [0]),
                         sum(1 for e in odd_eqs if e[0] == L + 1),
                         max([sum(len(v) for v in e[2].values()) for e in odd_eqs if e[0] == L + 1] + [0]), time.time() - t0), flush=True)
        extras = {}
        for i, c in enumerate(S.cols):
            if c[0] == 'u' and c[1] == 3:
                m = R.mons[c[3]]
                key = 'u%d_%d%d%d' % (c[2], m[0], m[1], m[2])
                extras[key] = X0[i] if sgn[i] == 1 else X1[i]
        return dict(ctx=ctx, names=names, gens=gens, params=list(params), extra_vars=list(extra_vars), inv=inv_eqs, odd=odd_eqs, X0=X0, X1=X1,
                    RALL=RALL, extras=extras, hgs=(h, g, s), pdirs=params, seconds=time.time() - t00)

    # ------------------------------------------------------------------ validation against M16's residual / Jacobian
    def validate(self, B, seed=1, verbose=True):
        """random point: (1) the invariant jet satisfies the pivot rows of every level, the even conditions equal
        Ccal x residual; (2) the first-order odd part: J(X0) X1 vanishes on the pivot rows, the odd rows equal
        Ccal x J(X0) X1; (3) X0 is sigma-even, X1 sigma-odd."""
        p, S, LTOP, lev = self.p, self.S, self.LTOP, self.lev
        rng = np.random.default_rng(seed)
        names = B['names']
        point = {nm: int(v) for nm, v in zip(names, rng.integers(1, p, len(names)))}
        oval = {nm: int(v) for nm, v in zip(self.onames_all, rng.integers(1, p, len(self.onames_all)))}

        def ev(f):
            v = f.subs(point)
            return 0 if v.is_zero() else int(v.leading_coefficient())
        X0n = np.zeros(self.nunk, dtype=np.int64); X1n = np.zeros(self.nunk, dtype=np.int64)
        for i in range(self.nunk):
            if lev[i] <= LTOP - 1:
                X0n[i] = ev(B['X0'][i])
                X1n[i] = sum(ev(f) * oval[n] for n, f in B['X1'][i].items()) % p
        ok = True
        ok &= not np.any(X0n[self.sgn == -1]) and not np.any(X1n[self.sgn == 1])
        for L in range(3, LTOP):
            la = self.LA[L]
            Y = X0n.copy(); Y[lev > L] = 0
            Y1 = X1n.copy(); Y1[lev > L] = 0
            res = S.residual(Y) % p
            lin = S.jacobian(Y) @ Y1 % p
            ok &= not np.any(res[la['rows'][la['pr']]])
            ok &= not np.any(lin[la['rows'][la['pr']]])
            r0, r1 = B['RALL'][L + 1]
            vals = la['Ccal_next'] @ res[self.rowsL[L + 1]] % p
            mine = np.array([ev(f) for f in r0])
            ok &= not np.any((vals - mine) % p)
            vals1 = la['Ccal_next'] @ lin[self.rowsL[L + 1]] % p
            mine1 = np.array([sum(ev(f) * oval[n] for n, f in d.items()) % p for d in r1])
            ok &= not np.any((vals1 - mine1) % p)
        if verbose:
            print('validation (random point; invariant jet, conditions, linearised odd part):', bool(ok), flush=True)
        return bool(ok)
