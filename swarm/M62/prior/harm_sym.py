"""M62 prior-art check, test 3: the comparison of harm_p0.py with (h0, g0, s0) SYMBOLIC.

qexp (M31) symbolic, its c-jet pivot rows recorded (harm_p0.QLog).  e50 (M50) symbolic with the fraction-free c-jet
elimination of swarm/M50/e50line.py (Line.run, copied below) but with the pivot rows P forced to qexp's rows of the same
stage (e50line itself picks P by rank at a random point, which is why M50 found only 9 of 55 rows proportional).
Then every one of the 55 + 55 conditions is tested for proportionality over Q(h0, g0, s0):
    F_M * c_Q(m0) - F_Q * c_M(m0) == 0   (m0 a jet monomial of F_Q, c_.(m0) its coefficient in Q[h0, g0, s0]),
an exact polynomial identity in python-flint; the ratio c_M(m0)/c_Q(m0) is reported (constant * monomial or not).

usage: harm_sym.py [--own] [--s0zero] [--n2zero] [--dump file]
  --own: e50line's own pivot rows (reference); --s0zero, --n2zero: the (ii) exports (s0 = 0; nr2 = ni2 = 0) of qexp
"""
import sys, os, time, random
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M50'))
import flint                                   # noqa: E402
from flint import fmpq_mpoly_ctx, Ordering    # noqa: E402
import harm_p0                                 # noqa: E402  (QLog; imports qexp, e50)
import e50line                                 # noqa: E402
from e50 import cjet_names, cjet_stage, adapted_names   # noqa: E402

PARS = ['h0', 'g0', 's0']
ADAPT = adapted_names(10)
CNAMES = PARS + ADAPT
CTX = fmpq_mpoly_ctx.get(CNAMES, Ordering.degrevlex)


def to_common(f, names):
    pos = [names.index(n) if n in names else None for n in CNAMES]
    for i, n in enumerate(names):
        if n not in CNAMES and f.degrees()[i] > 0:
            raise AssertionError('variable %s left in a condition' % n)
    d = {}
    for mon, co in f.to_dict().items():
        key = tuple(mon[p] if p is not None else 0 for p in pos)
        d[key] = co
    return CTX.from_dict(d)


def jet_coeff(F, m0):
    """coefficient of the jet monomial m0 (exponents of ADAPT) in F, as a polynomial in (h0, g0, s0)"""
    d = {}
    for mon, co in F.to_dict().items():
        if tuple(mon[3:]) == m0:
            d[tuple(mon[:3]) + (0,) * len(ADAPT)] = co
    return CTX.from_dict(d)


def prop(FM, FQ):
    """-> None if not proportional over Q(p), else the ratio (num, den) as strings"""
    if FM.is_zero() or FQ.is_zero():
        return None
    m0 = None
    best = None
    for mon in FQ.to_dict():
        j = tuple(mon[3:])
        best = j if best is None else best
    m0 = best
    cQ, cM = jet_coeff(FQ, m0), jet_coeff(FM, m0)
    if cM.is_zero():
        return None
    if not (FM * cQ - FQ * cM).is_zero():
        return None
    g = cQ.gcd(cM)
    return str(cM / g if not g.is_zero() else cM), str(cQ / g)


class LineForced(e50line.Line):
    forced = None
    subst = ()

    def run(self):
        """copy of e50line.Line.run (swarm/M50/e50line.py) with P = the rows whose labels are in self.forced[w]"""
        E = self.E
        t0 = time.time()
        raw = E.raw()
        if self.subst:                           # fixed-parameter exports: s0 = 0 and/or nr2 = 0 in the raw rows
            imgs = list(E.ctx.gens())
            for n in self.subst:
                imgs[E.ix[n]] = E.zero
            raw = {w: [(lab, f.compose(*imgs)) for lab, f in rows] for w, rows in raw.items()}
        cj = cjet_names(E.L)
        solved = []
        conds = {}
        self.deltas = {}
        self.plabs = {}
        rng = random.Random(5)
        for w in range(5, E.L + 1):
            labs = [lab for lab, f in raw[w]]
            rows = [f for lab, f in raw[w]]
            for names, nums, Delta in solved:
                rows = [self.strip(self.ff_subst(f, names, nums, Delta)) for f in rows]
            keep = [i for i, f in enumerate(rows) if not f.is_zero()]
            labs, rows = [labs[i] for i in keep], [rows[i] for i in keep]
            top = [n for n in cj if cjet_stage(n) == w]
            A = [[f.derivative(E.ix[n]) for n in top] for f in rows]
            for r, f in enumerate(rows):
                for j, n in enumerate(top):
                    assert self.param_only(A[r][j]), 'non-parameter coefficient of %s in %s' % (n, labs[r])
            b = []
            for r, f in enumerate(rows):
                br = f
                for j, n in enumerate(top):
                    br = br - A[r][j] * E.gen[n]
                assert all(br.degrees()[E.ix[n]] <= 0 for n in cj), 'c-jets left in b'
                b.append(br)
            if self.forced is not None:
                P = [i for i, lab in enumerate(labs) if lab in set(self.forced[w])]
                assert len(P) == len(top), 'stage %d: %d forced rows for %d c-jets' % (w, len(P), len(top))
            else:
                tvs = {n: Fraction(rng.randint(10, 10 ** 6), rng.randint(10, 10 ** 6)) for n in self.params}
                sub = {n: flint.fmpq(v.numerator, v.denominator) for n, v in tvs.items()}
                ev = lambda c: (c.subs(sub).leading_coefficient() if not c.is_zero() else flint.fmpq(0))
                Anum = [[ev(c) for c in row] for row in A]
                P, rk = [], 0
                for r in range(len(rows)):
                    cand = P + [r]
                    M = flint.fmpq_mat([Anum[i] for i in cand])
                    if M.rank() > rk:
                        P, rk = cand, rk + 1
                    if rk == len(top):
                        break
            self.plabs[w] = [labs[i] for i in P]
            AP = [A[i] for i in P]
            Delta = e50line.det(AP)
            assert not Delta.is_zero(), 'stage %d: forced pivot block singular' % w
            ge = self.guard_exponents(Delta)
            assert ge is not None, 'stage %d: Delta not a guard monomial' % w
            self.deltas[w] = (str(ge[0]), ge[1])
            adj = e50line.adjugate(AP)
            bP = [b[i] for i in P]
            nums = []
            for i in range(len(top)):
                acc = E.zero
                for j in range(len(top)):
                    acc = acc - adj[i][j] * bP[j]
                nums.append(acc)
            out = []
            for r in range(len(rows)):
                if r in P:
                    continue
                acc = Delta * b[r]
                for i in range(len(top)):
                    if A[r][i].is_zero():
                        continue
                    acc = acc - A[r][i] * sum((adj[i][j] * bP[j] for j in range(len(top))), E.zero)
                acc = self.strip(acc)
                if not acc.is_zero():
                    out.append((labs[r], acc))
            conds[w] = out
            solved.append((top, nums, Delta))
            print('  e50 stage %d: P %s, Delta = %s * h0^%d g0^%d s0^%d; %d conditions, %.1fs' % (
                w, self.plabs[w], ge[0], ge[1][0], ge[1][1], ge[1][2], len(out), time.time() - t0), flush=True)
        self.conds = conds
        return conds


def main():
    own = '--own' in sys.argv
    t0 = time.time()
    s0zero, n2zero = '--s0zero' in sys.argv, '--n2zero' in sys.argv
    Q = harm_p0.QLog(10, 'sym', 'sym', '0' if s0zero else 'sym', n2zero=n2zero, verbose=False)
    print('qexp QEng(10, sym, sym, %s, n2zero=%s)' % ('0' if s0zero else 'sym', n2zero), flush=True)
    for w in range(5, 11):
        Q.solve_stage(w)
    piv = {w: [lab for u, lab in Q.pivlog.get(w, [])] for w in range(5, 11)}
    print('qexp symbolic: %d conditions, stage counts %s, pending %s, %.1fs' % (
        len(Q.conditions), [sum(1 for c in Q.conditions if c[0] == w) for w in range(5, 11)], Q.pending, time.time() - t0), flush=True)
    print('qexp c-jet pivot rows: %s' % piv, flush=True)
    QC = {(st, lab): to_common(f, Q.names) for st, lab, f in Q.conditions}
    del Q
    LN = LineForced('sym', None, verbose=False)
    LN.forced = None if own else piv
    LN.subst = (['s0'] if s0zero else []) + (['nr2', 'ni2'] if n2zero else [])   # qexp n2zero: m_2 = nr2 + i ni2 = 0
    conds = LN.run()
    MC = {(w, lab): to_common(f, LN.E.names) for w in conds for lab, f in conds[w]}
    if '--dump' in sys.argv:                     # the e50 rows in e50line's .sing format, for swarm/M50/elim_line.py
        path = sys.argv[sys.argv.index('--dump') + 1]
        polys, st = [], []
        for w in sorted(conds):
            for lab, f in conds[w]:
                polys.append(e50line.sing_int_poly(f)); st.append(w)
        with open(path, 'w') as fo:
            fo.write('// e50 conditions, symbolic, c-jet pivot rows %s, %d rows\n' % ('own' if own else "of qexp", len(polys)))
            fo.write('ideal RAW =\n' + ',\n'.join(polys) + ';\n')
            fo.write('intvec ST = %s;\n' % ','.join(str(x) for x in st))
        print('dumped %d rows to %s' % (len(polys), path), flush=True)
    print('e50 symbolic (%s pivots): %d conditions, %.1fs' % ('own' if own else "qexp's", len(MC), time.time() - t0), flush=True)
    del LN
    nprop, ratios, notprop = 0, {}, []
    supp = lambda F: frozenset(tuple(m[3:]) for m in F.monoms())
    SQ = {k: supp(F) for k, F in QC.items()}
    SM = {k: supp(F) for k, F in MC.items()}
    for k in sorted(MC):
        cand = [k] if k in QC and SQ[k] == SM[k] else []
        cand += [kq for kq in QC if kq != k and SQ[kq] == SM[k]]
        hit = None
        for kq in cand:
            r = prop(MC[k], QC[kq])
            if r is not None:
                hit = (kq, r)
                break
        if hit is None:
            notprop.append(k)
        else:
            nprop += 1
            ratios[k] = hit
    unmatchedQ = [kq for kq in QC if not any(v[0] == kq for v in ratios.values())]
    for k in sorted(ratios):
        kq, (num, den) = ratios[k]
        print('  %s ~ qexp %s, ratio (%s)/(%s)' % (k, kq, num, den))
    print('e50 rows proportional over Q(h0,g0,s0) to a qexp row: %d of %d; not proportional: %s; qexp rows not hit: %s' % (
        nprop, len(MC), notprop, unmatchedQ))
    print('RESULT (%s pivots): %s' % ('own' if own else "qexp's", 'ALL e50 rows proportional to qexp rows and every qexp row hit'
                                      if not notprop and not unmatchedQ else 'NOT all proportional'))
    print('done %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
