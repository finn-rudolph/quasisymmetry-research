"""M94: M63's five stage-10 functionals F1..F5 = l_i(Phi_6(y)) ON THE JET SIDE along E_T(R) half-arcs that end at
g = 0, next to CORE10's rows core[8], core[5], core[9], core[6], core[17] at the matched CORE10 point.

Per arc point (float64, from M81's tracker as in jetorders.py):
  1. the stage-9 jet y (28 even coordinates of M56's Q-model, free ones 0) is polished at fixed (h, g, s) by Newton in
     arb (PREC bits, midpoints; numerical, not certified);
  2. Taylor coefficients of (chi, u) of levels <= 8 from M40's jet map X0 over Q (swarm/M65/work/x0_Q.pkl, M65 s12),
     chi by harmonic extension; level 9 by solving the level-9 equations of qslib.engines.jetsys.JetSys(9) (linear in
     the level-9 unknowns) with the level-9 kernel fixed by 14 normalisations (values NORM9, default 0);
  3. Phi_6 = [Delta(u.grad|grad chi|^2)]_6 from the polynomials chi (degree <= 9), u (degree <= 8) (M18 Lemma 1),
     F1..F5 by M63 Sec. 5 (F5 = 2240 h s l5o - Omega [x^3 z^3]);
  4. CORE10's point with nr2 = -e3_3 - 2hs, ni2 = -e3_1 (c10.Core.start, Newton in arb) and its five rows.
Prints log10 |F_i|, log10 |row_i| and log10 |row_i / F_i|, and the slopes of each against log10 |g|.
Checks printed: stage <= 9 residual of the JetSys jet; change of F_i under a random level-9 kernel normalisation.
Numerical (arb midpoints at PREC bits).  usage: jetF.py INDEX:DIRECTION:STEPS [PREC]
"""
import os, sys, json, math, pickle, random
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import flint
from flint import arb, fmpq, arb_mat
import arcs, c10
from ref_et56 import Model56
from qslib.engines.jetsys import JetSys

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')


def l10(a):
    a = abs(float(a.mid())) if isinstance(a, arb) else abs(float(a))
    return math.log10(a) if a > 0 else float('-inf')


def aq(c):
    return arb(fmpq(c.numerator, c.denominator))


class QModel:
    """the 28 even conditions of M56's Q-model in arb, with gradient"""
    def __init__(self):
        Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
        self.names = Q['names']; ix = {n: i for i, n in enumerate(self.names)}
        self.U = [i for i, n in enumerate(self.names[:33]) if n not in FREE]
        self.ih, self.ig, self.is_ = ix['ph'], ix['pg'], ix['ps']
        fr = [ix[n] for n in FREE]
        self.terms = []
        for r, lab in enumerate(Q['inv_labels']):
            for m, c in Q['inv'][lab].items():
                if any(m[i] for i in fr):
                    continue
                self.terms.append((r, c, tuple((i, e) for i, e in enumerate(m) if e)))
        self.maxe = max(e for _, _, f in self.terms for _, e in f)
        self._c = None

    def ev(self, val, grad=True):
        if self._c is None or self._prec != flint.ctx.prec:
            self._c = [aq(c) for _, c, _ in self.terms]; self._prec = flint.ctx.prec
        pw = [[arb(1), v] for v in val]
        for p in pw:
            for _ in range(self.maxe - 1):
                p.append(p[-1] * p[1])
        F = [arb(0)] * 28
        J = {}
        for (r, _, fac), c in zip(self.terms, self._c):
            f = [pw[v][e] for v, e in fac]
            t = c
            for a in f:
                t = t * a
            F[r] = F[r] + t
            if grad:
                for j, (v, e) in enumerate(fac):
                    d = c * e
                    if e > 1:
                        d = d * pw[v][e - 1]
                    for jj, a in enumerate(f):
                        if jj != j:
                            d = d * a
                    J[(r, v)] = J[(r, v)] + d if (r, v) in J else d
        return F, J

    def polish(self, y, h, g, s, its=12):
        """Newton on F(y; h, g, s) = 0 in the 28 non-free coordinates; returns y (arb midpoints), last step"""
        val = [arb(0)] * len(self.names)
        val[self.ih], val[self.ig], val[self.is_] = h, g, s
        y = [arb(float(v)) for v in y]
        last = None
        for it in range(its):
            for k, i in enumerate(self.U):
                val[i] = y[k]
            F, J = self.ev(val)
            A = arb_mat(28, 28, [J.get((r, i), arb(0)) for r in range(28) for i in self.U])
            b = arb_mat(28, 1, [-f for f in F])
            d = A.solve(b)
            y = [arb((y[k] + d[k, 0]).mid()) for k in range(28)]
            last = max(abs(float(d[k, 0].mid())) / max(1.0, abs(float(y[k].mid()))) for k in range(28))
            if last < 10.0 ** (-0.25 * flint.ctx.prec):
                break
        for k, i in enumerate(self.U):
            val[i] = y[k]
        return y, val, last


    def polish_ax0(self, y, h, s, its=40):
        """Newton on F(y27, s; h, g = 0) = 0 with e7_1 = 0 (the (AX0) stage-9 jets); y: 28 floats, s float.
        Returns y (28 arb, e7_1 = 0), s (arb), val, last step"""
        i71 = [self.names[i] for i in self.U].index('e7_1')
        keep = [k for k in range(28) if k != i71]
        val = [arb(0)] * len(self.names)
        val[self.ih], val[self.ig] = h, arb(0)
        y = [arb(float(v)) for v in y]; y[i71] = arb(0)
        s = arb(float(s))
        last = None
        for it in range(its):
            for k, i in enumerate(self.U):
                val[i] = y[k]
            val[self.is_] = s
            F, J = self.ev(val)
            cols = [self.U[k] for k in keep] + [self.is_]
            A = arb_mat(28, 28, [J.get((r, i), arb(0)) for r in range(28) for i in cols])
            b = arb_mat(28, 1, [-f for f in F])
            d = A.solve(b)
            st = max(abs(float(d[k, 0].mid())) / max(1.0, abs(float((y[keep[k]] if k < 27 else s).mid()))) for k in range(28))
            lam = 1.0 if st < 0.5 else 0.5 / st
            for k in range(27):
                y[keep[k]] = arb((y[keep[k]] + lam * d[k, 0]).mid())
            s = arb((s + lam * d[27, 0]).mid())
            last = st
            if st < 10.0 ** (-0.25 * flint.ctx.prec):
                break
        for k, i in enumerate(self.U):
            val[i] = y[k]
        val[self.is_] = s
        return y, s, val, last


class Jet9:
    """Taylor coefficients of a stage-9 jet from the kernel coordinates; Phi_6 and M63's functionals"""
    def __init__(self):
        self.Q = pickle.load(open(os.path.join(ROOT, 'swarm/M65/work/x0_Q.pkl'), 'rb'))
        self.JS = JS = JetSys(9)
        self.maxdeg = [0] * len(self.Q['names'])
        for dct in self.Q['X0']:
            for mon in dct:
                for i, e in enumerate(mon):
                    if e > self.maxdeg[i]:
                        self.maxdeg[i] = e
        self.X0t = [[(tuple((i, e) for i, e in enumerate(mon) if e), c) for mon, c in dct.items()] for dct in self.Q['X0']]
        lev9c = [j for j in range(JS.n) if JS.collev[j] == 9]
        self.c9 = lev9c; self.c9ix = {j: k for k, j in enumerate(lev9c)}
        self.r9 = [e for e in range(JS.m) if JS.rowlev[e] == 9]
        self.r9ix = {e: k for k, e in enumerate(self.r9)}
        # 14 normalisations of the level-9 kernel: [x^9]chi, [x^8 y]chi, [x^8]u_z, [x^7 y]u_z, [x^a y^b]u_x (a+b = 8), [x^8]u_y
        nz = [JS.ic[(9, 0, 0)], JS.ic[(8, 1, 0)], JS.iu[2][(8, 0, 0)], JS.iu[2][(7, 1, 0)], JS.iu[1][(8, 0, 0)]]
        nz += [JS.iu[0][(a, 8 - a, 0)] for a in range(9)]
        self.norm = [self.c9ix[j] for j in nz]
        self.lin9 = [(int(e), int(i), int(c)) for e, i, c in JS.lin if JS.rowlev[e] == 9]
        self.bil9 = [(int(e), int(i1), int(i2), int(c)) for e, i1, i2, c in JS.bil if JS.rowlev[e] == 9 and c != 0]
        self.con9 = [(int(e), int(c)) for e, c in JS.con if JS.rowlev[e] == 9]

    def taylor(self, val, norm9=None):
        """val: arb values of the 36 names.  Returns X (JetSys(9) vector, all levels), residual check"""
        JS = self.JS; Q = self.Q
        pw = [[arb(1)] for _ in val]
        for i, v in enumerate(val):
            for _ in range(self.maxdeg[i]):
                pw[i].append(pw[i][-1] * v)
        xv = []
        for terms in self.X0t:
            tot = arb(0)
            for fac, c in terms:
                t = aq(c)
                for i, e in fac:
                    t = t * pw[i][e]
                tot = tot + t
            xv.append(tot)
        X = [arb(0)] * JS.n
        chi = {}
        for i, c in enumerate(Q['cols']):
            if c[0] == 'chi':
                chi[tuple(Q['free'][c[2]])] = xv[i]
            else:
                X[JS.iu[c[2]][tuple(Q['mons'][c[3]])]] = xv[i]
        for deg in range(1, 9):
            for cz in range(2, deg + 1):
                for a in range(deg - cz, -1, -1):
                    b = deg - cz - a
                    t = (a + 2) * (a + 1) * chi.get((a + 2, b, cz - 2), arb(0)) + (b + 2) * (b + 1) * chi.get((a, b + 2, cz - 2), arb(0))
                    chi[(a, b, cz)] = -t / (cz * (cz - 1))
        for m, v in chi.items():
            if 1 <= sum(m) <= 8:
                X[JS.ic[m]] = v
        # level 9: r = r0 + A9 x9
        n9 = len(self.c9); m9 = len(self.r9)
        r0 = [arb(0)] * m9
        A = {}
        for e, c in self.con9:
            r0[self.r9ix[e]] += c
        for e, i, c in self.lin9:
            if i in self.c9ix:
                k = (self.r9ix[e], self.c9ix[i]); A[k] = A.get(k, arb(0)) + c
            else:
                r0[self.r9ix[e]] += c * X[i]
        for e, i1, i2, c in self.bil9:
            a1 = i1 in self.c9ix; a2 = i2 in self.c9ix
            if a1 and a2:
                raise ValueError('two level-9 unknowns in a level-9 equation')
            if a1:
                k = (self.r9ix[e], self.c9ix[i1]); A[k] = A.get(k, arb(0)) + c * X[i2]
            elif a2:
                k = (self.r9ix[e], self.c9ix[i2]); A[k] = A.get(k, arb(0)) + c * X[i1]
            else:
                r0[self.r9ix[e]] += c * X[i1] * X[i2]
        rows = m9 + len(self.norm)
        Am = arb_mat(rows, n9)
        for (r, cidx), v in A.items():
            Am[r, cidx] = v
        bm = arb_mat(rows, 1)
        for r in range(m9):
            bm[r, 0] = -r0[r]
        for k, cidx in enumerate(self.norm):
            Am[m9 + k, cidx] = arb(1)
            bm[m9 + k, 0] = arb(0) if norm9 is None else arb(norm9[k])
        At = Am.transpose()
        x9 = (At * Am).solve(At * bm)
        res = Am * x9 - bm
        rmax = max(abs(float(res[r, 0].mid())) for r in range(rows))
        for k, j in enumerate(self.c9):
            X[j] = arb(x9[k, 0].mid())
        return X, rmax

    def polys(self, X):
        JS = self.JS
        chi = [dict() for _ in range(10)]; u = [[dict() for _ in range(9)] for _ in range(3)]
        for m, j in JS.ic.items():
            chi[sum(m)][m] = X[j]
        for c in range(3):
            for m, j in JS.iu[c].items():
                u[c][sum(m)][m] = X[j]
        return chi, u

    @staticmethod
    def d(P, i):
        out = {}
        for m, v in P.items():
            if m[i]:
                mm = list(m); mm[i] -= 1
                out[tuple(mm)] = v * m[i]
        return out

    @staticmethod
    def mul(A, B, out):
        for ma, va in A.items():
            for mb, vb in B.items():
                k = (ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])
                out[k] = out[k] + va * vb if k in out else va * vb

    def phi6(self, X):
        chi, u = self.polys(X)
        dchi = [[self.d(chi[p + 1], i) for p in range(9)] for i in range(3)]      # [d_i chi]_p, p = 0..8
        F = [dict() for _ in range(10)]
        for dd in range(1, 10):
            for i in range(3):
                for p in range(0, dd + 1):
                    q = dd - p
                    if p <= 8 and q <= 8:
                        self.mul(dchi[i][p], dchi[i][q], F[dd])
        uF = {}
        for i in range(3):
            for a in range(0, 9):
                b = 8 - a
                self.mul(u[i][a], self.d(F[b + 1], i), uF)
        phi = {}
        for m, v in uF.items():
            for i in range(3):
                if m[i] >= 2:
                    mm = list(m); mm[i] -= 2; mm = tuple(mm)
                    t = v * (m[i] * (m[i] - 1))
                    phi[mm] = phi[mm] + t if mm in phi else t
        return phi, chi, u

    def functionals(self, X, h, g, s):
        phi, chi, u = self.phi6(X)
        P = lambda *m: phi.get(tuple(m), arb(0))
        q = 2 * u[2][2].get((2, 0, 0), arb(0))
        Om = (-13440 * h * u[1][2].get((2, 0, 0), arb(0)) - 20160 * h * u[0][2].get((1, 1, 0), arb(0))
              + 53760 * s * chi[3].get((2, 1, 0), arb(0)) + q * (134400 * h * h + 134400 * h * s - 107520 * s * s)
              + 967680 * h ** 3 * s - 436800 * h * h * g * s + 322560 * h * h * s * s - 430080 * h * g * s * s
              - 967680 * h * s ** 3 - 40320 * h * s + 3360 * g * s)
        F1 = P(1, 0, 5); F2 = P(1, 1, 4); F3 = 3 * P(3, 0, 3) + P(1, 2, 3)
        F4 = P(3, 1, 2) + P(1, 3, 2) - 12 * (h + 2 * s) * P(3, 0, 3)
        l5o = P(3, 2, 1) + 2 * P(1, 4, 1) - 2 * (h + 2 * s) * (P(3, 1, 2) - P(1, 3, 2))
        F5 = 2240 * h * s * l5o - Om * P(3, 0, 3)
        return [F1, F2, F3, F4, F5], dict(q=q, Om=Om, phi=phi, l5o=l5o)


def main():
    arg = sys.argv[1]
    PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    flint.ctx.prec = PREC
    idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    QM = QModel(); J9 = Jet9(); C = c10.Core()
    Un = [QM.names[i] for i in QM.U]
    st = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
    print('# jetF.py arc %d %s: re-tracked %d points, end %s; PREC %d bits' % (idx, dn, len(col), out.get('end'), PREC))
    gs = np.array([abs(Y[9]) for _, Y in col])
    kmin = int(np.argmin(gs))
    targets = [float(t) for t in os.environ.get('GLIST', '-1.5,-2,-2.5,-3,-3.5,-4,-4.5,-5').split(',')]
    done = []
    for e in targets:
        cand = [k for k in range(kmin + 1) if abs(math.log10(gs[k] + 1e-300) - e) < 0.25]
        if not cand:
            continue
        k = min(cand, key=lambda k: abs(math.log10(gs[k] + 1e-300) - e) + (0 if all(gs[j] < gs[k] * 1.5 for j in range(k, kmin + 1)) else 9))
        if k not in done:
            done.append(k)
    print('# columns: g | log10|F1..F5| (jet) | log10|core[8],[5],[9],[6],[17]| | log10|core/F| | checks: polish step, '
          'level-9 residual, max rel change of F under another level-9 normalisation, CORE10 Newton step')
    rec = []
    rnd = random.Random(1)
    for k in done:
        step, Y = col[k]
        h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
        try:
            y = M.lift(Xk, h)
            I, d25, d26 = M.choose_I(y, h, g, s)
            w = M.init_w(y, h, g, s, I)
            z = np.concatenate([y, w, [g, s]])
            z, res, last, cond = M.newton64(z, h, I, its=12)
        except Exception as ex:
            print('   step %d: lift failed (%s)' % (step, ex)); continue
        gf, sf = float(z[54].real), float(z[55].real)
        if os.environ.get('ONLYPTS'):
            print('PT %+.6e %.10f %+.10f' % (gf, h, sf)); continue
        ha, ga, sa = arb(h), arb(gf), arb(sf)
        yb, val, pstep = QM.polish(z[:28].real, ha, ga, sa)
        Xj, r9 = J9.taylor(val)
        Fj, info = J9.functionals(Xj, ha, ga, sa)
        Xj2, _ = J9.taylor(val, norm9=[rnd.uniform(-1, 1) for _ in range(14)])
        Fj2, _ = J9.functionals(Xj2, ha, ga, sa)
        dF = max(abs(float((a - b).mid())) / max(abs(float(a.mid())), 1e-300) for a, b in zip(Fj, Fj2))
        # CORE10
        e31 = yb[Un.index('e3_1')]; e33 = yb[Un.index('e3_3')]
        nr2 = -e33 - 2 * ha * sa; ni2 = -e31
        rows = None; clast = float('nan'); match = float('nan')
        try:
            cands = C.start(h, gf, sf, float(nr2.mid()), float(ni2.mid()))
            cd = C.coeffs(c10.INFO, ha, ga, sa)
            for resid, x0 in cands[:6]:
                xc, clast, cits = C.newton([arb(float(v)) for v in x0], ha, ga, sa, PREC, tol_bits=PREC // 2)
                match = max(abs(float((xc[2] - nr2).mid())), abs(float((xc[4] - ni2).mid())))
                if match < 1e-9 * (1 + abs(float(nr2.mid())) + abs(float(ni2.mid()))):
                    rows = [C.ev(cd[j], xc, deriv=False)[0] for j in range(5)]
                    break
        except Exception as ex:
            print('   step %d: CORE10 failed (%s)' % (step, ex))
        lf = [l10(f) for f in Fj]
        lr = [l10(r) for r in rows] if rows else [float('nan')] * 5
        rec.append((math.log10(abs(gf)), lf, lr))
        print('   g %+.3e | %s | %s | %s | %.0e %.0e %.0e %.0e match %.0e' % (
            gf, ' '.join('%7.2f' % v for v in lf), ' '.join('%7.2f' % v for v in lr),
            ' '.join('%7.2f' % (a - b) for a, b in zip(lr, lf)), pstep, r9, dF, float(clast) if clast == clast else -1, match), flush=True)
    if os.environ.get('AX0') and done:
        # the (AX0) stage-9 jet next to the last point (if any): F1..F5 there (g = 0)
        ya, sa0, vala, alast = QM.polish_ax0([float(v.mid()) for v in yb], ha, sf)
        lo = [k for k, n in enumerate(Un) if int(n[1]) <= 5]
        D = max(abs(float((ya[k] - yb[k]).mid())) for k in lo)
        print('#  (AX0) Newton from the last point (g %+.3e): last step %.1e, s0 - s = %+.3e, max |d y_lo| = %.3e' %
              (gf, alast, float((sa0 - sa).mid()), D))
        if alast < 1e-20:
            Xa, r9a = J9.taylor(vala)
            Fa, infa = J9.functionals(Xa, ha, arb(0), sa0)
            print('#  at the (AX0) stage-9 jet (h %.8f, g 0, s %.8f; e7_1 = 0): F1..F5 = %s (level-9 residual %.0e)' %
                  (h, float(sa0.mid()), ' '.join('%+.6e' % float(f.mid()) for f in Fa), r9a))
            print('#  at the last arc point:                                        F1..F5 = %s' %
                  ' '.join('%+.6e' % float(f.mid()) for f in Fj))
            # dependence on t = e7_1 at g = 0
            i71 = Un.index('e7_1'); i83 = Un.index('e8_3')
            valt = list(vala); valt[QM.U[i71]] = arb(1)
            # restore F = 0 with e7_1 = 1 by a Newton step in the other coordinates (affine in levels >= 6)
            for _ in range(3):
                Ft, Jt = QM.ev(valt)
                keep = [k for k in range(28) if k != i71]
                A = arb_mat(28, 28, [Jt.get((r, i), arb(0)) for r in range(28) for i in [QM.U[k] for k in keep] + [QM.is_]])
                dd = A.solve(arb_mat(28, 1, [-f for f in Ft]))
                for k in range(27):
                    valt[QM.U[keep[k]]] = arb((valt[QM.U[keep[k]]] + dd[k, 0]).mid())
                valt[QM.is_] = arb((valt[QM.is_] + dd[27, 0]).mid())
            Xt, _ = J9.taylor(valt)
            Ft5, _ = J9.functionals(Xt, ha, arb(0), valt[QM.is_])
            print('#  same jet with e7_1 = 1 (others re-solved; s change %.1e):       F1..F5 = %s' %
                  (abs(float((valt[QM.is_] - sa0).mid())), ' '.join('%+.6e' % float(f.mid()) for f in Ft5)))
    if len(rec) >= 3:
        lg = np.array([r[0] for r in rec]); A = np.vstack([lg, np.ones_like(lg)]).T
        slF = [np.linalg.lstsq(A, np.array([r[1][i] for r in rec]), rcond=None)[0][0] for i in range(5)]
        slR = [np.linalg.lstsq(A, np.array([r[2][i] for r in rec]), rcond=None)[0][0] for i in range(5)]
        print('#  slopes d log|F_i| / d log|g| (jet):    ' + ' '.join('%+.2f' % v for v in slF))
        print('#  slopes d log|row_i| / d log|g| (CORE10): ' + ' '.join('%+.2f' % v for v in slR))
        print('#  slopes of log|row_i / F_i|:              ' + ' '.join('%+.2f' % (a - b) for a, b in zip(slR, slF)))


if __name__ == '__main__':
    main()
