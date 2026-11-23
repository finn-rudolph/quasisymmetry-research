"""M81: CORE10 at a real E_T jet.  Stage-9 core core[0..4] and the five informative stage-10 rows core[8], core[5],
core[9], core[6], core[17] (M65, fact 13aaadad) in x = (s1v, s2v, nr2, nr3, ni2) over the parameters (h0, g0, s0).

CORE10: rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz (sha256-pinned as in swarm/M65/review/ref_iv_transport.py).
Tools:
  Core.start(h, g, s, nr2, ni2): the CORE10 stage-9 point with the given (nr2, ni2) (dictionary nr2 = q/2 = -e3_3 - 2hs,
      ni2 = -r/2 = -e3_1): core[0], core[2], core[3] are linear in s2v; with nr2, ni2 fixed, eliminate s2v (two
      determinants), then nr3 (resultant): a univariate polynomial in s1v; every root is completed and the candidate
      with the smallest residual of all five core rows is returned (exact rational arithmetic on 53-bit inputs).
  Core.coeffs(rows, h, g, s): the rows as polynomials in x with arb (ball) coefficients at ball parameters.
  Core.newton / Core.krawczyk_param: Newton at the midpoint parameters; parametric Krawczyk (arb): for every p in the
      parameter box exactly one zero of core[0..4] in the box X.
  Core.rows_on_box: certified signs of the informative rows on X x P and log10 |f| / f_abs (f_abs: the sum of the
      absolute values of the terms at the midpoint, M65's scale).
"""
import gzip, json, hashlib, os, math, time
from fractions import Fraction
import flint
from flint import arb, fmpq, fmpz, fmpq_mpoly_ctx, Ordering, fmpq_poly, arb_mat

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHA = '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'
VARS = ('s1v', 's2v', 'nr2', 'nr3', 'ni2', 'h0', 'g0', 's0')
INFO = (8, 5, 9, 6, 17)


def load_core():
    blob = open(os.path.join(ROOT, 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz'), 'rb').read()
    assert hashlib.sha256(blob).hexdigest() == SHA
    raw = json.loads(gzip.decompress(blob).decode())
    idx = [raw['names'].index(v) for v in VARS]
    polys = []
    for P_ in raw['stage10']['polys']:
        d = {}
        for mon, c in P_:
            assert sum(mon) == sum(mon[i] for i in idx)
            e = tuple(mon[i] for i in idx)
            d[e] = d.get(e, 0) + int(Fraction(c))
        polys.append({e: c for e, c in d.items() if c})
    return polys


def a2q(a):
    """midpoint of an arb as an exact fmpq"""
    m, e = a.mid().man_exp()
    e = int(e)
    return fmpq(m * fmpz(2) ** e) if e >= 0 else fmpq(m, fmpz(2) ** (-e))


class Core:
    def __init__(self):
        self.P = load_core()
        self.ctx = fmpq_mpoly_ctx.get(VARS, Ordering.degrevlex)
        self._mp = {}
        # group terms by x-monomial: rows[j][ex] = list of (a, b, c, coeff)
        self.G = []
        for p in self.P:
            g = {}
            for e, c in p.items():
                g.setdefault(e[:5], []).append((e[5], e[6], e[7], c))
            self.G.append(g)

    def mpoly(self, j):
        if j not in self._mp:
            self._mp[j] = self.ctx.from_dict({e: c for e, c in self.P[j].items()})
        return self._mp[j]

    # ---------------------------------------------------------------- start point by elimination
    def start(self, h, g, s, nr2, ni2, verbose=False):
        """real CORE10 stage-9 point with given nr2, ni2 at parameters (h, g, s); inputs floats or Fractions"""
        F = lambda v: fmpq(Fraction(v).numerator, Fraction(v).denominator)
        sub = {'h0': F(h), 'g0': F(g), 's0': F(s), 'nr2': F(nr2), 'ni2': F(ni2)}
        P = [self.mpoly(j).subs(sub) for j in range(5)]
        ab = []
        for j in (0, 2, 3):
            b = P[j].derivative('s2v')
            a = P[j] - b * self.ctx.gens()[1]
            ab.append((a, b))
        (a0, b0), (a2, b2), (a3, b3) = ab
        R1 = a0 * b2 - a2 * b0
        R2 = a0 * b3 - a3 * b0
        res = R1.resultant(R2, 'nr3')
        # res is a polynomial in s1v only
        dct = res.to_dict()
        deg = max(e[0] for e in dct)
        co = [fmpq(0)] * (deg + 1)
        for e, c in dct.items():
            assert all(x == 0 for k, x in enumerate(e) if k != 0)
            co[e[0]] = c
        up = fmpq_poly(co)
        roots = up.complex_roots() if deg > 0 else []
        cands = []
        old = flint.ctx.prec
        flint.ctx.prec = 200
        try:
            for rt, mult in roots:
                if abs(rt.imag.mid()) > 1e-6 * (1 + abs(rt.real.mid())):
                    continue
                s1 = rt.real.mid()
                s1q = a2q(arb(s1))
                # nr3 from R1(s1, nr3) and R2(s1, nr3): roots of R1 in nr3
                r1 = R1.subs({'s1v': s1q}).to_dict()
                d1 = max(e[3] for e in r1) if r1 else 0
                c1 = [fmpq(0)] * (d1 + 1)
                for e, c in r1.items():
                    c1[e[3]] = c
                if d1 == 0:
                    continue
                for rt3, m3 in fmpq_poly(c1).complex_roots():
                    if abs(rt3.imag.mid()) > 1e-6 * (1 + abs(rt3.real.mid())):
                        continue
                    n3q = a2q(arb(rt3.real.mid()))
                    bb = b0.subs({'s1v': s1q, 'nr3': n3q}).to_dict()
                    aa = a0.subs({'s1v': s1q, 'nr3': n3q}).to_dict()
                    bv = sum(bb.values(), fmpq(0)); av = sum(aa.values(), fmpq(0))
                    if bv == 0:
                        continue
                    s2q = -av / bv
                    x = [s1q, s2q, F(nr2), n3q, F(ni2)]
                    resid = self.resid_float(x, h, g, s)
                    cands.append((resid, [float(Fraction(int(v.p), int(v.q))) for v in x]))
        finally:
            flint.ctx.prec = old
        cands.sort(key=lambda t: t[0])
        if verbose:
            print('start: resultant degree %d, %d real roots, candidates %s' % (deg, len(roots), [('%.1e' % c[0]) for c in cands[:5]]))
        return cands

    def resid_float(self, x, h, g, s):
        """max over core[0..4] of |f| / f_abs at a rational point (float)"""
        xf = [float(Fraction(int(v.p), int(v.q))) if isinstance(v, fmpq) else float(v) for v in x]
        pv = xf + [float(h), float(g), float(s)]
        worst = 0.0
        for j in range(5):
            val = 0.0; ab = 0.0
            for e, c in self.P[j].items():
                t = c
                for i in range(8):
                    if e[i]:
                        t = t * pv[i] ** e[i]
                val += t; ab += abs(t)
            worst = max(worst, abs(val) / ab)
        return worst

    # ---------------------------------------------------------------- ball evaluation
    def coeffs(self, rows, h, g, s, absval=False):
        """for each row: dict x-monomial -> arb coefficient sum_(a,b,c) coef h^a g^b s^c (h, g, s arb)"""
        out = []
        for j in rows:
            G = self.G[j]
            mb = max(t[1] for L in G.values() for t in L); mc = max(t[2] for L in G.values() for t in L)
            ma = max(t[0] for L in G.values() for t in L)
            hh, gg, ss = (abs(h), abs(g), abs(s)) if absval else (h, g, s)
            hp = [arb(1)]; gp = [arb(1)]; sp = [arb(1)]
            for _ in range(ma): hp.append(hp[-1] * hh)
            for _ in range(mb): gp.append(gp[-1] * gg)
            for _ in range(mc): sp.append(sp[-1] * ss)
            d = {}
            for ex, L in G.items():
                acc = arb(0)
                for a, b, c, cf in L:
                    acc += (abs(cf) if absval else cf) * (hp[a] * gp[b] * sp[c])
                d[ex] = acc
            out.append(d)
        return out

    @staticmethod
    def ev(cd, x, deriv=True):
        """value and gradient (5) of sum_ex c_ex x^ex at arb point/box x"""
        md = [0] * 5
        for ex in cd:
            for i in range(5):
                if ex[i] > md[i]:
                    md[i] = ex[i]
        pw = []
        for i in range(5):
            t = [arb(1)]
            for _ in range(md[i]):
                t.append(t[-1] * x[i])
            pw.append(t)
        val = arb(0)
        grad = [arb(0)] * 5
        for ex, c in cd.items():
            m = c
            for i in range(5):
                if ex[i]:
                    m = m * pw[i][ex[i]]
            val += m
            if deriv:
                for i in range(5):
                    if ex[i]:
                        t = c * ex[i]
                        for k in range(5):
                            e = ex[k] - (1 if k == i else 0)
                            if e:
                                t = t * pw[k][e]
                        grad[i] = grad[i] + t
        return val, grad

    def newton(self, x, h, g, s, prec, its=30, tol_bits=None):
        flint.ctx.prec = prec
        cd = self.coeffs(range(5), arb(h), arb(g), arb(s))
        x = [arb(v) for v in x]
        last = None
        for it in range(its):
            F = []; J = []
            for j in range(5):
                v, gr = self.ev(cd[j], x)
                F.append(v); J.append(gr)
            Jm = arb_mat([[J[j][i].mid() for i in range(5)] for j in range(5)])
            Fm = arb_mat([[F[j].mid()] for j in range(5)])
            dx = Jm.solve(Fm, nonstop=True)
            x = [arb((x[i] - dx[i, 0]).mid()) for i in range(5)]
            last = max(float(abs(dx[i, 0]).mid()) / (1 + float(abs(x[i]).mid())) for i in range(5))
            if tol_bits is not None and last < 2.0 ** (-tol_bits):
                break
        return x, last, it + 1

    def krawczyk_param(self, m, Pg, Ps, rho_bits, prec, h=1):
        """m: midpoint (5 arb, exact dyadics); Pg, Ps: arb parameter balls; h exact.  X = m +- |m| 2^-rho.
        Returns ok, max |K - m| / rad, X (list of arb)."""
        flint.ctx.prec = prec
        cd = self.coeffs(range(5), arb(h), Pg, Ps)
        X = []
        for v in m:
            r = abs(v.mid()) * arb(2) ** (-rho_bits)
            if r == 0:
                r = arb(2) ** (-rho_bits)
            X.append(arb(v.mid(), r.upper()))
        Fm = []; JX = []
        for j in range(5):
            v, _ = self.ev(cd[j], [arb(t.mid()) for t in m], deriv=False)
            Fm.append(v)
            _, gr = self.ev(cd[j], X)
            JX.append(gr)
        A = arb_mat([[JX[j][i].mid() for i in range(5)] for j in range(5)])
        Y = A.inv(nonstop=True)
        Ym = arb_mat([[Y[a, b].mid() for b in range(5)] for a in range(5)])
        ok = True; marg = 0.0
        for a in range(5):
            acc = arb(m[a].mid())
            for k in range(5):
                acc -= Ym[a, k] * Fm[k]
            for b in range(5):
                e = arb(1 if a == b else 0)
                for k in range(5):
                    e -= Ym[a, k] * JX[k][b]
                acc += e * (X[b] - arb(m[b].mid()))
            lo_ok = (acc.lower() > X[a].lower())
            hi_ok = (acc.upper() < X[a].upper())
            ok = ok and bool(lo_ok) and bool(hi_ok)
            rad = X[a].rad()
            dev = max(abs(acc.upper() - m[a].mid()), abs(m[a].mid() - acc.lower()))
            marg = max(marg, float(dev.mid()) / float(rad.mid()) if float(rad.mid()) > 0 else float('inf'))
        return ok, marg, X

    def rows_on_box(self, X, Pg, Ps, prec, rows=INFO, h=1):
        """certified sign of each row on X x P, and log10 |f(mid)| / f_abs(mid)"""
        flint.ctx.prec = prec
        cd = self.coeffs(rows, arb(h), Pg, Ps)
        cda = self.coeffs(rows, arb(h), arb(Pg.mid()), arb(Ps.mid()), absval=True)
        cdm = self.coeffs(rows, arb(h), arb(Pg.mid()), arb(Ps.mid()))
        xm = [arb(t.mid()) for t in X]
        xa = [abs(t) for t in xm]
        out = []
        for k, j in enumerate(rows):
            v, _ = self.ev(cd[k], X, deriv=False)
            vm, _ = self.ev(cdm[k], xm, deriv=False)
            va, _ = self.ev(cda[k], xa, deriv=False)
            sign = '+' if v > 0 else ('-' if v < 0 else '0?')
            rel = float(abs(vm).mid()) / float(va.mid()) if float(va.mid()) > 0 else float('nan')
            out.append(dict(row=j, sign=sign, val=float(vm.mid()), fabs=float(va.mid()),
                            log10rel=math.log10(rel) if rel > 0 else -999.0,
                            relrad=float(v.rad()) / float(va.mid())))
        return out
