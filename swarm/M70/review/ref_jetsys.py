"""Referee of M70: second engine for item 1 (S1, S2) in M36's JetSys (qslib.engines.jetsys: the witness system written
from its definition, independent of M16's vj, M21's exporter and M40's engine), exact mod p.

At a stage-9 jet the odd Jacobian A (odd rows x odd unknowns of levels 3..9) is block lower triangular by level with
diagonal blocks T_L; eliminating the invertible parts of the T_L leaves the linearised conditions on the kernel
coordinates, so rank C_JetSys = rank A - sum_L rank T_L. (Only at jets that solve the lower levels: JetSys keeps the
redundant rows of the system (div [u, B] = u.grad Lap chi - B.grad div u and the like), which are dependent only where
the residuals vanish; at random invariant jets this count is 27, not M40's rank C. So the comparison is made at
stage-9 jets only; `part1` documents the count at random jets.)
The check (F_p-rational invariant stage-9 jets of a slice): the jets from M70's EC9 (msolve), the full even jet by EC9's
own substitution (free coordinates random), transported into JetSys by M40's X0 (levels <= 8); then JetSys's own
checks: all equations of levels <= 8 vanish, the level-9 equations are solvable (stage-9 conditions), parity; then
rank C_JetSys, dim Pi and "v in Pi" from JetSys's Jacobian, against M70's composed odd core N at the same jet.
usage: ref_jetsys.py p h,g,s [h,g,s ...]   (needs $M70_TMP with M70's pickles; msolve);  ref_jetsys.py p random;
       ref_jetsys.py p h0 g,s [g,s ...]   (the guard plane h = 0 with M70's h = 0 chart; h0_chart.pkl)
"""
import sys, os, time, random
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
for d in ('swarm/M70', 'swarm/M40', 'swarm/M46', ''):
    sys.path.insert(0, os.path.join(ROOT, d))
from flint import nmod_mat, nmod_mpoly_ctx, Ordering
from qslib.engines.jetsys import JetSys, monomials
import crosscheck as cc          # M70's loaders (EC9, composed N) and specialisation; the thing under check
import m40_point as mp
from m40_engine import Model

E3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def is_odd(col):
    m = col[-1]
    par = (m[1] + m[2]) % 2
    if col[0] == 'chi' or col[1] == 0:
        return par == 0
    return par == 1


def rank(rows, p):
    return nmod_mat(rows, p).rank() if rows and rows[0] else 0


class JS9:
    def __init__(self, p):
        self.p = p
        J = self.J = JetSys(9)
        self.lev = [int(x) for x in J.collev]
        self.rlev = [int(x) for x in J.rowlev]
        self.odd = [is_odd(c) for c in J.cols]
        self.lin = [tuple(int(x) for x in t) for t in J.lin]
        self.bil = [tuple(int(x) for x in t) for t in J.bil]
        self.con = [tuple(int(x) for x in t) for t in J.con]

    def normal_form(self, X, h, g, s):
        p, J = self.p, self.J
        inv2 = pow(2, -1, p)
        X[J.ic[(0, 0, 1)]] = 1
        X[J.iu[2][(0, 0, 0)]] = 1
        P, T, u11, u12, u21 = 0, -h, 0, (h - g * inv2) % p, (2 * s - h + g * inv2) % p
        Hs = [[-P, -T, 1], [-T, P, 0], [1, 0, 0]]
        U = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]
        for i in range(3):
            for j in range(i, 3):
                X[J.ic[add(E3[i], E3[j])]] = (Hs[i][j] * inv2 if i == j else Hs[i][j]) % p
            for j in range(3):
                X[J.iu[i][E3[j]]] = U[i][j] % p

    def harmonic(self, chi, top):
        """complete chi (dict monomial -> value mod p, given for z-exponent <= 1) by Laplace up to degree top"""
        p = self.p
        for deg in range(2, top + 1):
            for cz in range(2, deg + 1):
                for a in range(deg - cz, -1, -1):
                    b = deg - cz - a
                    t = (a + 2) * (a + 1) * chi.get((a + 2, b, cz - 2), 0) + (b + 2) * (b + 1) * chi.get((a, b + 2, cz - 2), 0)
                    chi[(a, b, cz)] = (-t * pow(cz * (cz - 1), -1, p)) % p
        return chi

    def residual(self, X):
        p = self.p
        r = [0] * self.J.m
        for e, c in self.con:
            r[e] += c
        for e, i, c in self.lin:
            r[e] += c * X[i]
        for e, i1, i2, c in self.bil:
            r[e] += c * X[i1] * X[i2]
        return [v % p for v in r]

    def jac(self, X):
        p, J = self.p, self.J
        M = [[0] * J.n for _ in range(J.m)]
        for e, i, c in self.lin:
            M[e][i] += c
        for e, i1, i2, c in self.bil:
            M[e][i1] += c * X[i2]
            M[e][i2] += c * X[i1]
        return [[v % p for v in r] for r in M]

    def analyse(self, X, v=None):
        """rank C_JetSys, the per-level counts, dim Pi and (if v is given) v in Pi"""
        p, J = self.p, self.J
        Jm = self.jac(X)
        oc = [i for i in range(J.n) if self.odd[i] and self.lev[i] >= 3]
        ec = [i for i in range(J.n) if not self.odd[i] and self.lev[i] >= 2]
        orow, mixed = [], 0
        for e in range(J.m):
            ho = any(Jm[e][i] for i in oc); he = any(Jm[e][i] for i in ec)
            mixed += ho and he
            if ho:
                orow.append(e)
        # rows that see only levels <= 2 but have P / u11 entries count as odd rows too
        eP = {J.ic[(2, 0, 0)]: (-pow(2, -1, p)) % p, J.ic[(0, 2, 0)]: pow(2, -1, p)}
        eu = {J.iu[0][(1, 0, 0)]: 1, J.iu[1][(0, 1, 0)]: p - 1}
        for e in range(J.m):
            if e not in orow and (sum(Jm[e][i] * c for i, c in eP.items()) % p or sum(Jm[e][i] * c for i, c in eu.items()) % p):
                orow.append(e)
        A = [[Jm[e][i] for i in oc] for e in orow]
        cP = [sum(Jm[e][i] * c for i, c in eP.items()) % p for e in orow]
        cu = [sum(Jm[e][i] * c for i, c in eu.items()) % p for e in orow]
        rA = rank(A, p)
        levels = sorted(set(self.lev[i] for i in oc))
        per = {}
        sumT = 0
        for L in levels:
            cL = [k for k, i in enumerate(oc) if self.lev[i] == L]
            rL = [k for k, e in enumerate(orow) if self.rlev[e] == L]
            T = [[A[r][c] for c in cL] for r in rL]
            rT = rank(T, p) if rL else 0
            # rows of level L must not see columns of a higher level (triangularity)
            hi = any(A[r][c] for r in rL for c in range(len(oc)) if self.lev[oc[c]] > L)
            per[L] = (len(cL), len(rL), rT, len(cL) - rT, len(rL) - rT, hi)
            sumT += rT
        rC = rA - sumT
        rM = rank([a + [x, y] for a, x, y in zip(A, cP, cu)], p)
        dimPi = 2 - (rM - rA)
        vin = None
        if v is not None:
            vin = rank([a + [(v[0] * x + v[1] * y) % p] for a, x, y in zip(A, cP, cu)], p) == rA
        return dict(rA=rA, rC=rC, per=per, dimPi=dimPi, vin=vin, mixed=mixed, nodd=len(oc), nrow=len(orow))


def part1(p, ntr=3, seed=7):
    rng = random.Random(seed)
    S = JS9(p)
    J = S.J
    for locus in ('generic', 'h=0', 's=0'):
        out = []
        for _ in range(ntr):
            h, g, s = (rng.randrange(1, p) for _ in range(3))
            if locus == 'h=0':
                h = 0
            if locus == 's=0':
                s = 0
            X = [0] * J.n
            S.normal_form(X, h, g, s)
            chi = {}
            for m in monomials(3, 8):
                if m[2] <= 1 and not is_odd(('chi', m)):
                    chi[m] = rng.randrange(p)
            S.harmonic(chi, 8)
            for m, val in chi.items():
                if sum(m) >= 3:
                    X[J.ic[m]] = val if not is_odd(('chi', m)) else 0
            for c in range(3):
                for m in monomials(2, 7):
                    if not is_odd(('u', c, m)):
                        X[J.iu[c][m]] = rng.randrange(p)
            R = S.analyse(X)
            out.append(R)
        R0 = out[0]
        print('part 1, %-7s mod %d: rank C_JetSys at %d random invariant jets: %s; mixed rows %s; odd unknowns of levels 3..9: '
              '%d, odd rows %d' % (locus, p, ntr, [r['rC'] for r in out], [r['mixed'] for r in out], R0['nodd'], R0['nrow']))
        print('   per level L: (odd unknowns, odd rows, rank T_L, kernel coordinates, conditions, sees higher level): %s'
              % {L: v for L, v in R0['per'].items()})
        print('   kernel coordinates of levels 3..8: %d; conditions of levels 3..9: %d' % (
            sum(v[3] for L, v in R0['per'].items() if L <= 8), sum(v[4] for v in R0['per'].values())), flush=True)


def part2(p, slices):
    S = JS9(p)
    J = S.J
    M9 = Model(p, 9, verbose=False)
    R = M9.R
    free_h = R.harmonic_basis()[2]
    rng = random.Random(3)
    E, NC = cc.E, cc.NC
    names = E['names']; pidx = cc.pidx
    for arg in slices:
        t0 = time.time()
        h, g, s = [int(x) % p for x in arg.split(',')]
        ctx = nmod_mpoly_ctx.get(tuple(cc.CORE), p, Ordering.degrevlex)
        ec9 = [cc.spec(f, p, [h, g, s], ctx) for f in E['core']]
        st, orbits = mp.solve_points(ec9, cc.CORE, p, os.path.join(os.environ['M70_TMP'], 'refjs_%d.ms' % os.getpid()), threads=1)
        B = M9.build(Fraction(h), Fraction(g), Fraction(s), verbose=False)
        ctxN = nmod_mpoly_ctx.get(tuple(cc.CORE + ['t']), p, Ordering.degrevlex)
        Nsp = [[cc.spec(f, p, [h, g, s], ctxN) for f in r] for r in NC['N']]
        rat = [ob for ob in orbits if ob.deg == 1]
        print('part 2, (%s) mod %d: EC9 %s, %d orbits, %d F_p-rational' % (arg, p, st, len(orbits), len(rat)), flush=True)
        for ob in rat:
            K = ob.K
            co = {n: int(str(ob.coords[n])) for n in cc.CORE}
            # M70's N at the jet (the object under check)
            Nv = [[mp.eval_poly(f, list(ctxN.names()), ob.coords, K) for f in r] for r in Nsp]
            rC6 = mp.rank_K([r[:4] for r in Nv], K); rN = mp.rank_K(Nv, K)
            qN = (-2 * co['e3_3'] - 4 * h * s) % p
            vP, vu = (qN + 4 * h * s) % p, (-qN + (g - 4 * h) * s) % p
            vinN = mp.rank_K([r[:4] + [K(vP) * r[4] + K(vu) * r[5]] for r in Nv], K) == rC6
            # full even jet by EC9's substitution, free coordinates random
            vals = dict(co)
            for n in E['free']:
                vals[n] = rng.randrange(p)
            for (v, num, cf) in reversed(E['elim']):
                tot = 0
                for m, c in num.items():
                    t = int(c) % p
                    for i, e in enumerate(m):
                        if e:
                            t = t * pow([h, g, s][pidx.index(i)] if i in pidx else vals[names[i]], e, p) % p
                    tot += t
                (m0, c0), = cf.items()
                den = int(c0) % p
                for i, e in enumerate(m0):
                    if e:
                        den = den * pow([h, g, s][pidx.index(i)], e, p) % p
                vals[v] = tot * pow(den, -1, p) % p
            ev = [vals[n] for n in B['names']]
            bad = sum(1 for (_, _, f) in B['inv'] if int(f(*ev)) % p)
            # transport by X0 (levels <= 8)
            X = [0] * J.n
            chi = {}
            point = {n: vals[n] for n in B['names']}
            for i, c in enumerate(M9.S.cols):
                if M9.lev[i] > 8:
                    continue
                f = B['X0'][i].subs(point)
                val = 0 if f.is_zero() else int(f.leading_coefficient())
                if c[0] == 'chi':
                    chi[tuple(int(a) for a in free_h[c[2]])] = val
                else:
                    X[J.iu[c[2]][tuple(int(a) for a in R.mons[c[3]])]] = val
            S.harmonic(chi, 8)
            for m, val in chi.items():
                if 1 <= sum(m) <= 8:
                    X[J.ic[m]] = val
            P_, T_, u11_, u12_, u21_, k_ = J.second_jet(X)
            nf_ok = (P_ % p == 0 and (T_ + h) % p == 0 and u11_ % p == 0 and (u12_ - h + g * pow(2, -1, p)) % p == 0
                     and (u21_ - 2 * s + h - g * pow(2, -1, p)) % p == 0 and k_ % p == 1)
            r = S.residual(X)
            res8 = sum(1 for e in range(J.m) if S.rlev[e] <= 8 and r[e])
            # level 9: affine in the level-9 unknowns; solvable <=> the stage-9 conditions hold in JetSys
            Jm = S.jac(X)
            r9 = [e for e in range(J.m) if S.rlev[e] == 9]
            c9 = [i for i in range(J.n) if S.lev[i] == 9]
            A9 = [[Jm[e][i] for i in c9] for e in r9]
            rk9 = rank(A9, p); rk9b = rank([a + [(-r[e]) % p] for a, e in zip(A9, r9)], p)
            oddX = sum(1 for i in range(J.n) if S.odd[i] and X[i])
            qJ = 2 * X[J.iu[2][(2, 0, 0)]] % p
            vJ = ((qJ + 4 * h * s) % p, (-qJ + (g - 4 * h) * s) % p)
            Ra = S.analyse(X, vJ)
            agree = (Ra['rC'] == 22 + rC6) and (Ra['dimPi'] == 2 - (rN - rC6)) and (Ra['vin'] == vinN) and qJ == qN
            print('   jet %s: engine even conditions non-zero: %d; JetSys: normal form %s, residual rows of level <= 8 '
                  'non-zero: %d, level 9 solvable: %s, odd coefficients non-zero: %d, mixed rows: %d; q equal: %s' % (
                      co, bad, nf_ok, res8, rk9 == rk9b, oddX, Ra['mixed'], qJ == qN))
            print('      JetSys: rank C = %d, dim Pi = %d, v in Pi: %s;  M70 N: rank C\' = %d (rank C = %d), rank N = %d, '
                  'dim Pi = %d, v in Pi: %s;  agree: %s' % (Ra['rC'], Ra['dimPi'], Ra['vin'], rC6, 22 + rC6, rN,
                                                            2 - (rN - rC6), vinN, agree), flush=True)
        print('   (%.0fs)' % (time.time() - t0), flush=True)


def part2_h0(p, points):
    """the same check on the guard plane h = 0 with M70's h = 0 chart (h0_chart.py, h0_rigid.py): the even core
    (11 equations in 10 unknowns) solved at (0, g, s), the jet by the chart's substitution (free coordinates random),
    JetSys's rank C, dim Pi, v in Pi against M70's N0 (12 x 11) at the same e7_5"""
    import h0_rigid as HR
    S = JS9(p)
    J = S.J
    M9 = Model(p, 9, verbose=False)
    R = M9.R
    free_h = R.harmonic_basis()[2]
    rng = random.Random(5)
    H, names, ctx, Nc, allv = HR.composed_N0()
    Jv = H['core_vars']
    vsN = Jv + ['e7_5']
    pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]
    for arg in points:
        g, s = [int(x) % p for x in arg.split(',')]
        hgs = [0, g, s]

        def spec(d, vs):
            RR = nmod_mpoly_ctx.get(tuple(vs), p, Ordering.degrevlex)
            dd = {}
            for m, c in d.items():
                if m[pidx[0]]:
                    continue
                v = int(c) * pow(g, m[pidx[1]], p) * pow(s, m[pidx[2]], p) % p
                if v:
                    key = tuple(m[names.index(n)] for n in vs)
                    dd[key] = (dd.get(key, 0) + v) % p
            return RR.from_dict({k: v for k, v in dd.items() if v})
        core = [spec(d, Jv) for d in H['core']]
        st, orbits = mp.solve_points(core, Jv, p, os.path.join(os.environ['M70_TMP'], 'refjs0_%d.ms' % os.getpid()), threads=1)
        B = M9.build(Fraction(0), Fraction(g), Fraction(s), verbose=False)
        N0 = [[spec(f.to_dict(), vsN) for f in r] for r in Nc]
        nc = len(N0[0]) - 2
        print('h = 0, (g, s) = (%s) mod %d: even core %s, %d orbits' % (arg, p, st, len(orbits)), flush=True)
        for ob in orbits:
            if ob.deg != 1:
                continue
            K = ob.K
            vals = {n: int(str(ob.coords[n])) for n in Jv}
            for n in H['free']:
                vals[n] = rng.randrange(p)
            for (v, num, cf) in reversed(H['elim']):
                tot = 0
                for m, c in num.items():
                    if m[pidx[0]]:
                        continue
                    t = int(c) % p
                    for i, e in enumerate(m):
                        if e:
                            t = t * pow(hgs[pidx.index(i)] if i in pidx else vals[names[i]], e, p) % p
                    tot += t
                (m0, c0), = cf.items()
                den = int(c0) % p
                for i, e in enumerate(m0):
                    if e:
                        den = den * pow(hgs[pidx.index(i)], e, p) % p
                vals[v] = tot * pow(den, -1, p) % p
            ev = [vals[n] for n in B['names']]
            bad = sum(1 for (_, _, f) in B['inv'] if int(f(*ev)) % p)
            c = {n: K(vals[n]) for n in vsN}
            Nv = [[mp.eval_poly(f, vsN, c, K) for f in r] for r in N0]
            rC0 = mp.rank_K([r[:nc] for r in Nv], K); rN0 = mp.rank_K(Nv, K)
            vP, vu = (-2 * vals['e3_3']) % p, (2 * vals['e3_3'] + g * s) % p
            vinN = mp.rank_K([r[:nc] + [K(vP) * r[nc] + K(vu) * r[nc + 1]] for r in Nv], K) == rC0
            X = [0] * J.n
            chi = {}
            point = {n: vals[n] for n in B['names']}
            for i, col in enumerate(M9.S.cols):
                if M9.lev[i] > 8:
                    continue
                f = B['X0'][i].subs(point)
                val = 0 if f.is_zero() else int(f.leading_coefficient())
                if col[0] == 'chi':
                    chi[tuple(int(a) for a in free_h[col[2]])] = val
                else:
                    X[J.iu[col[2]][tuple(int(a) for a in R.mons[col[3]])]] = val
            S.harmonic(chi, 8)
            for m, val in chi.items():
                if 1 <= sum(m) <= 8:
                    X[J.ic[m]] = val
            r = S.residual(X)
            res8 = sum(1 for e in range(J.m) if S.rlev[e] <= 8 and r[e])
            Jm = S.jac(X)
            r9 = [e for e in range(J.m) if S.rlev[e] == 9]
            c9 = [i for i in range(J.n) if S.lev[i] == 9]
            A9 = [[Jm[e][i] for i in c9] for e in r9]
            solv = rank(A9, p) == rank([a + [(-r[e]) % p] for a, e in zip(A9, r9)], p)
            qJ = 2 * X[J.iu[2][(2, 0, 0)]] % p
            Ra = S.analyse(X, (qJ % p, (-qJ + g * s) % p))
            agree = Ra['rC'] == 16 + rC0 and Ra['dimPi'] == 2 - (rN0 - rC0) and Ra['vin'] == vinN
            print('   jet: engine even conditions non-zero %d; JetSys residual rows of level <= 8 non-zero %d, level 9 solvable %s, '
                  'mixed rows %d; JetSys: rank C = %d, dim Pi = %d, v in Pi %s; M70 N0: rank C0\' = %d (rank C = %d), '
                  'rank N0 = %d, dim Pi = %d, v in Pi %s; agree %s' % (bad, res8, solv, Ra['mixed'], Ra['rC'], Ra['dimPi'],
                  Ra['vin'], rC0, 16 + rC0, rN0, 2 - (rN0 - rC0), vinN, agree), flush=True)


if __name__ == '__main__':
    p = int(sys.argv[1])
    if len(sys.argv) == 2 or sys.argv[2] == 'random':
        part1(p)
    elif sys.argv[2] == 'h0':
        part2_h0(p, sys.argv[3:])
    else:
        part2(p, sys.argv[2:])
