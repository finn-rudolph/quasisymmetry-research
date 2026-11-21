"""M62 prior-art check, test 2: are the c-jet-free raw rows of the two exporters (qexp, M31; e50, M50) the SAME rows
once the c-jets are solved from the same pivot rows?  Exact over Q at one rational point (default p0 = (1, -2, 3/2)).

qexp solves the top c-jets of stage w from rows it picks itself (smallest row with a unit coefficient); e50 from its own
picks.  Different pivot rows give equivalent but different conditions (they differ by multiples of lower conditions),
which is why M50 found only 9 of 55 rows proportional.  Here qexp's pivot rows are recorded (QLog: a copy of
qexp.QEng.solve_stage with one logging line), e50's c-jet elimination is rerun with exactly those rows as pivots
(elim_forced: a copy of e50.eliminate_cjets restricted to the given rows), and the 55 + 55 conditions are compared
label by label: proportional over Q?  Reference: the same comparison with e50's own pivot rows.

usage: harm_p0.py [h0,g0,s0]
"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M50'))
import qexp    # noqa: E402
import e50     # noqa: E402

ADAPT = e50.adapted_names(10)


class QLog(qexp.QEng):
    """qexp.QEng with the c-jet pivot rows recorded (solve_stage copied from swarm/M31/qexp.py l. 370-449)"""
    pivlog = None

    def solve_stage(self, w):
        if self.pivlog is None:
            self.pivlog = {}
        chi, ls = self.chi_at_stage(w)
        res = self.fields(chi)
        eqs = []
        for nm in ('T', 'D'):
            ser, N = res[nm]
            assert N == w - 4, (nm, N, w)
            for key in sorted(ser):
                if sum(key) == w - 4:
                    eqs.append(['%s[%d,%d,%d]' % ((nm,) + key), self.canon(ser[key])])
        self.rawlabels = getattr(self, 'rawlabels', {})
        self.rawlabels[w] = [lab for lab, f in eqs]
        unknowns = []
        for m in range(w if w % 2 else w - 1, 4, -2):
            unknowns += ['cr%d_%d' % (m, w - m), 'ci%d_%d' % (m, w - m)]
        unknowns += list(self.pending)
        solved = {}
        remaining = list(unknowns)
        progress = True
        while progress and remaining:
            progress = False
            for u in list(remaining):
                iu = self.ix[u]
                best = None
                for r, (lab, f) in enumerate(eqs):
                    if f.is_zero() or f.degrees()[iu] != 1:
                        continue
                    cf = f.derivative(iu)
                    inv = self.unit_inverse(cf)
                    if inv is None:
                        continue
                    if best is None or len(f) < len(eqs[best[0]][1]):
                        best = (r, cf, inv)
                if best is None:
                    continue
                r, cf, inv = best
                f = eqs[r][1]
                self.pivlog.setdefault(w, []).append((u, eqs[r][0]))          # the one added line
                expr = self.canon((self.gen[u] * cf - f) * inv)
                neweqs = []
                for r2, (lab2, f2) in enumerate(eqs):
                    if r2 == r or f2.is_zero():
                        continue
                    if f2.degrees()[iu] > 0:
                        A = f2.derivative(iu)
                        assert A.degrees()[iu] == 0
                        f2 = self.canon(f2 - A * self.gen[u] + A * expr)
                    if not f2.is_zero():
                        neweqs.append([lab2, f2])
                eqs = neweqs
                for n2 in list(solved):
                    if solved[n2].degrees()[iu] > 0:
                        A = solved[n2].derivative(iu)
                        solved[n2] = self.canon(solved[n2] - A * self.gen[u] + A * expr)
                solved[u] = expr
                remaining.remove(u)
                progress = True
                break
        for n, e in solved.items():
            if n in self.pending:
                self.pending.remove(n)
                raise RuntimeError('pending c-jet solved late: not implemented (%s)' % n)
            self.val[n] = e
        for n in remaining:
            if n not in self.pending:
                self.pending.append(n)
        new = []
        seen = set(str(f) for st, lab, f in self.conditions)
        for lab, f in eqs:
            f = self.clear_z(f)
            if f.is_zero():
                continue
            key = str(f)
            if key in seen:
                continue
            seen.add(key)
            new.append((w, lab, f))
        self.conditions += new
        return res, ls


def elim_forced(E, raw, piv):
    """copy of e50.eliminate_cjets (swarm/M50/e50.py l. 346-412); pivot rows restricted to piv[w] (labels) if given"""
    ctx = E.ctx
    cj = e50.cjet_names(E.L)
    solved = {}
    conds, log = {}, []
    for w in range(5, E.L + 1):
        rows = list(raw[w])
        if solved:
            imgs = [solved.get(n, E.gen[n]) for n in E.names]
            rows = [(lab, f.compose(*imgs)) for lab, f in rows]
        top = [n for n in cj if e50.cjet_stage(n) == w]
        rows = [[lab, f] for lab, f in rows if not f.is_zero()]
        allowed = None if piv is None else set(piv.get(w, []))
        for n in top:
            iv = E.ix[n]
            cand = [r for r in rows if r[1].degrees()[iv] == 1 and (allowed is None or r[0] in allowed)]
            if not cand:
                raise AssertionError('stage %d: %s cannot be solved from the given rows' % (w, n))
            r = min(cand, key=lambda r: len(r[1]))
            f = r[1]
            cf = f.derivative(iv)
            assert cf.is_constant()
            c = cf.leading_coefficient()
            expr = (E.gen[n] * cf - f) * E.ctx.constant(c ** -1)
            log.append((w, n, r[0]))
            if allowed is not None:
                allowed.discard(r[0])
            new = []
            for r2 in rows:
                if r2 is r:
                    continue
                f2 = r2[1]
                if f2.degrees()[iv] == 1:
                    a2 = f2.derivative(iv)
                    f2 = f2 - a2 * E.gen[n] + a2 * expr
                new.append([r2[0], f2])
            rows = new
            for m in list(solved):
                if solved[m].degrees()[iv] == 1:
                    a2 = solved[m].derivative(iv)
                    solved[m] = solved[m] - a2 * E.gen[n] + a2 * expr
            solved[n] = expr
        rows = [(lab, f) for lab, f in rows if not f.is_zero()]
        for lab, f in rows:
            assert all(f.degrees()[E.ix[n]] == 0 for n in cj), 'c-jet left in %s' % lab
        conds[w] = rows
    return conds, log


def canon_dict(f, names):
    """{(exponents over ADAPT): Fraction}"""
    pos = [names.index(n) if n in names else None for n in ADAPT]
    out = {}
    for mon, co in f.to_dict().items():
        for i, n in enumerate(names):
            if mon[i] and n not in ADAPT:
                raise AssertionError('variable %s left in a condition' % n)
        key = tuple(mon[p] if p is not None else 0 for p in pos)
        out[key] = Fraction(int(co.p), int(co.q))
    return out


def proportional(a, b):
    if set(a) != set(b):
        return False
    k = next(iter(a))
    lam = a[k] / b[k]
    return all(a[m] == lam * b[m] for m in a)


def compare(Q, M, tag):
    """Q: [(stage, label, dict)], M: {w: [(label, dict)]}"""
    qd = {(st, lab): d for st, lab, d in Q}
    md = {(w, lab): d for w in M for lab, d in M[w]}
    both = sorted(set(qd) & set(md))
    prop = [k for k in both if proportional(qd[k], md[k])]
    bystage = {}
    for (w, lab) in both:
        bystage.setdefault(w, [0, 0])[0] += 1
    for (w, lab) in prop:
        bystage[w][1] += 1
    onlyq = sorted(set(qd) - set(md)); onlym = sorted(set(md) - set(qd))
    # an unmatched row counts as matched if it is proportional to some row of the other side (qexp drops a condition
    # that is identical to an earlier one; e50 does not)
    for k in onlym:
        hit = [kq for kq in qd if proportional(md[k], qd[kq])]
        print('  e50-only row %s proportional to qexp rows %s' % (k, hit))
        if hit:
            prop.append(k); both.append(k)
    for k in onlyq:
        hit = [km for km in md if proportional(qd[k], md[km])]
        print('  qexp-only row %s proportional to e50 rows %s' % (k, hit))
        if hit:
            prop.append(k); both.append(k)
    print('%s: qexp %d conditions, e50 %d; same labels %d; proportional %d; by stage (labels, proportional) %s; '
          'labels only in qexp %s, only in e50 %s' % (tag, len(qd), len(md), len(both), len(prop),
                                                     {w: tuple(v) for w, v in sorted(bystage.items())}, onlyq, onlym), flush=True)
    return len(prop), len(both), len(qd), len(md)


def main():
    pt = [Fraction(x) for x in (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2').split(',')]
    t0 = time.time()
    Q = QLog(10, str(pt[0]), str(pt[1]), str(pt[2]), verbose=False)
    for w in range(5, 11):
        Q.solve_stage(w)
    qconds = [(st, lab, canon_dict(f, Q.names)) for st, lab, f in Q.conditions]
    print('point %s; qexp: %d conditions, stage counts %s, pending %s (%.1fs)' % (
        pt, len(qconds), [sum(1 for c in qconds if c[0] == w) for w in range(5, 11)], Q.pending, time.time() - t0), flush=True)
    piv = {w: [lab for u, lab in Q.pivlog.get(w, [])] for w in range(5, 11)}
    print('qexp c-jet pivot rows: %s' % piv, flush=True)
    E = e50.Exporter(10, point=tuple(pt), p=0, verbose=False)
    raw = E.raw()
    for w in range(5, 11):
        lq, lm = Q.rawlabels[w], [lab for lab, f in raw[w]]
        if sorted(lq) != sorted(lm):
            print('stage %d: raw label sets differ: qexp-only %s, e50-only %s' % (w, sorted(set(lq) - set(lm)), sorted(set(lm) - set(lq))))
    own, logo = elim_forced(E, raw, None)
    print('e50 own c-jet pivot rows: %s' % {w: [lab for ww, n, lab in logo if ww == w] for w in range(5, 11)}, flush=True)
    harm, logh = elim_forced(E, raw, piv)
    tod = lambda C: {w: [(lab, canon_dict(f, E.names)) for lab, f in C[w]] for w in C}
    print('e50 done (%.1fs)' % (time.time() - t0), flush=True)
    compare(qconds, tod(own), 'e50 OWN pivots   ')
    np_, nb, nq, nm = compare(qconds, tod(harm), 'e50 qexp PIVOTS  ')
    ok = np_ == nb and nb >= max(nq, nm)
    print('RESULT at %s: %s' % (pt, 'ALL %d conditions proportional label by label (harmonised pivots)' % nq if ok
                                 else 'NOT all proportional (%d of %d / %d)' % (np_, nq, nm)))
    print('done %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
