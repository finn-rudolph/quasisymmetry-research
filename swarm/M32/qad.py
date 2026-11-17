"""M32: wrapper around M31's characteristic-0 exporter (swarm/M31/qexp.py, class QEng, imported by path) with
elimination of adapted variables that occur linearly with a CONSTANT (rational) pivot after each stage, as M25's mod-p
engine does (Eng.solve_core_linear).  Used with numeric rational (h0, g0, s0).

    E = QAd(L, h0, g0, s0); E.run()  ->  E.conds: list of (stage, poly) in the remaining adapted variables,
    E.sub: dict name -> polynomial (the eliminated variables in terms of the remaining ones).
"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(os.path.dirname(HERE), 'M31'))
from qexp import QEng, Qf          # noqa: E402
from flint import fmpq


class _Gen(dict):
    def __init__(self, base, sub):
        dict.__init__(self, base)
        self.sub = sub

    def __getitem__(self, k):
        s = self.sub.get(k)
        return s if s is not None else dict.__getitem__(self, k)


class QAd(QEng):
    def __init__(self, L, h0, g0, s0, n2zero=False, verbose=False, protect=()):
        QEng.__init__(self, L, str(h0), str(g0), str(s0), n2zero=n2zero, verbose=verbose)
        self.rawgen = dict(self.gen)
        self.sub = {}
        self.gen = _Gen(self.rawgen, self.sub)
        self.adapted = [n for n in self.names if n[0] in 'asn' and n not in ('s0',)]
        self.protect = set(protect)
        self.conds = []
        self.elim_log = []

    def _subst(self, f, name, expr):
        iu = self.ix[name]
        if f.is_zero() or f.degrees()[iu] == 0:
            return f
        imgs = [self.rawgen[n] for n in self.names]
        imgs[iu] = expr
        return f.compose(*imgs)

    def eliminate(self):
        changed = True
        while changed:
            changed = False
            for st, f in self.conds:
                if f.is_zero():
                    continue
                dg = f.degrees()
                for n in self.adapted:
                    if n in self.sub or n in self.protect:
                        continue
                    iu = self.ix[n]
                    if dg[iu] != 1:
                        continue
                    cf = f.derivative(iu)
                    if cf.is_zero() or cf.total_degree() != 0:
                        continue
                    cv = cf.coeffs()[0]
                    expr = (self.rawgen[n] * cv - f) * fmpq(cv.q, cv.p)
                    for k in list(self.sub):
                        self.sub[k] = self._subst(self.sub[k], n, expr)
                    self.sub[n] = expr
                    for k in list(self.val):          # solved c-jets (they contain the raw adapted variables)
                        self.val[k] = self._subst(self.val[k], n, expr)
                    new = []
                    for st2, f2 in self.conds:
                        f2 = self._subst(f2, n, expr)
                        if not f2.is_zero():
                            new.append((st2, self.primitive(f2)))
                    self.conds = new
                    self.elim_log.append((st, n))
                    changed = True
                    break
                if changed:
                    break
        seen = set(); out = []
        for st, f in self.conds:
            key = str(f)
            if key not in seen:
                seen.add(key); out.append((st, f))
        self.conds = out

    def run(self, Lmax=None, verbose=False):
        t0 = time.time()
        for w in range(5, (Lmax or self.L) + 1):
            n0 = len(self.conditions)
            self.solve_stage(w)
            for st, lab, f in self.conditions[n0:]:
                self.conds.append((st, f))
            n1 = len(self.elim_log)
            self.eliminate()
            if verbose:
                print('stage %d: eliminated %s; %d conditions left, terms %s (%.1fs)'
                      % (w, [n for st, n in self.elim_log[n1:]], len(self.conds), [len(f) for st, f in self.conds], time.time() - t0), flush=True)
        return self.conds

    def used(self, polys=None):
        polys = [f for st, f in self.conds] if polys is None else polys
        u = set()
        for f in polys:
            for i, d in enumerate(f.degrees()):
                if d:
                    u.add(i)
        return [self.names[i] for i in range(self.nv) if i in u]


def write_msolve_Q(path, E, polys, extra_lines=()):
    vs = E.used(polys)
    with open(path, 'w') as fh:
        fh.write(','.join(vs) + '\n0\n')
        fh.write(',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    return vs
