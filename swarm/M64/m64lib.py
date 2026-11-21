"""M64 library: M31's exporter (swarm/M31/qexp.py) with the un-normalised raw rows kept.

QEngRaw.solve_stage(w) is a copy of QEng.solve_stage that also stores
  self.rawrows[w] = {label: canonical row BEFORE clear_z}   (Taylor coefficients of T, D with the solved c-jets
                                                             substituted; zg = 1/g0)
  self.cpiv[w]    = [(c-jet, label of its pivot row)]
The normalised conditions (self.conditions) are unchanged, so everything stays comparable with M31's exports.
Helpers: coefficient of an unknown in a row as a dict {(eh, eg, es, extra...): Fraction} with zg folded into g0^-1.
"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
import qexp


class QEngRaw(qexp.QEng):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.rawrows = {}
        self.cpiv = {}
        self.fieldsat = {}

    def solve_stage(self, w):
        t0 = time.time()
        chi, ls = self.chi_at_stage(w)
        res = self.fields(chi)
        eqs = []
        for nm in ('T', 'D'):
            ser, N = res[nm]
            assert N == w - 4, (nm, N, w)
            for key in sorted(ser):
                if sum(key) == w - 4:
                    eqs.append(['%s[%d,%d,%d]' % ((nm,) + key), self.canon(ser[key])])
        unknowns = []
        for m in range(w if w % 2 else w - 1, 4, -2):
            unknowns += ['cr%d_%d' % (m, w - m), 'ci%d_%d' % (m, w - m)]
        unknowns += list(self.pending)
        solved = {}
        remaining = list(unknowns)
        progress = True
        cp = []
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
                cp.append((u, eqs[r][0], str(cf)))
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
        self.rawrows[w] = {lab: f for lab, f in eqs if not f.is_zero()}
        self.cpiv[w] = cp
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
        if self.verbose:
            print('stage %d: solved %d c-jets, %d raw rows, %d new conditions (%.1fs)'
                  % (w, len(solved), len(self.rawrows[w]), len(new), time.time() - t0), flush=True)
        return res, ls

    # ---------------------------------------------------------------- coefficient helpers
    def coef(self, f, v):
        """coefficient polynomial of unknown v in f (f must be of degree <= 1 in v), or None"""
        iv = self.ix[v]
        d = f.degrees()[iv]
        if d == 0:
            return None
        assert d == 1, (v, d)
        return f.derivative(iv)

    def laurent(self, c, extra=()):
        """c: polynomial in h0, g0, s0, zg and the unknowns listed in extra -> {(eh, eg - ez, es, extra...): Fraction};
        returns None if c involves other variables"""
        ih, ig, is_, iz = self.ix['h0'], self.ix['g0'], self.ix['s0'], self.ix['zg']
        ie = [self.ix[n] for n in extra]
        ok = set([ih, ig, is_, iz] + ie)
        out = {}
        for mon, co in c.to_dict().items():
            for i, e in enumerate(mon):
                if e and i not in ok:
                    return None
            key = (int(mon[ih]), int(mon[ig]) - int(mon[iz]), int(mon[is_])) + tuple(int(mon[i]) for i in ie)
            out[key] = out.get(key, Fraction(0)) + Fraction(int(co.p), int(co.q))
        return {k: v for k, v in out.items() if v}


def lshow(d, names=('h', 'g', 's')):
    """pretty-print a laurent dict"""
    if d is None:
        return 'jet-dependent'
    if not d:
        return '0'
    out = []
    for k in sorted(d, reverse=True):
        mono = '*'.join('%s^%d' % (names[i], e) if e != 1 else names[i] for i, e in enumerate(k) if e)
        out.append('%s%s' % (d[k], ('*' + mono) if mono else ''))
    return ' + '.join(out)


def ladd(a, b, cb=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + v * cb
    return {k: v for k, v in out.items() if v}


def lscale(a, c):
    return {k: v * c for k, v in a.items() if v * c}


def lmul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(i + j for i, j in zip(k1, k2))
            out[k] = out.get(k, Fraction(0)) + v1 * v2
    return {k: v for k, v in out.items() if v}
