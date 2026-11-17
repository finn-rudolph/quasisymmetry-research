"""Helpers for the staircase elimination of the linearised line system (output of f0_fuchs.py)."""
import pickle
import sympy as sp


def uname(ix):
    return ('sig%d' if ix % 3 == 0 else ('nr%d' if ix % 3 == 1 else 'ni%d')) % (ix // 3)


def load(fn):
    """returns (syms dict, rows) with rows[(eq, absolute exponent offset)] = {unknown name: sympy polynomial expr}"""
    d = pickle.load(open(fn, 'rb'))
    rn = d['rn']
    S = sp.symbols(rn)
    sd = dict(zip(rn, S))

    def conv(pd):
        e = 0
        for mon, co in pd.items():
            t = sp.Rational(int(co.p), int(co.q))
            for s, m in zip(S, mon):
                if m:
                    t = t * s**int(m)
            e += t
        return e
    rows = {}
    for nm, (e, L) in d['res'].items():
        for r, lf in enumerate(L):
            rows[(nm, e + r)] = {uname(ix): conv(v) for ix, v in lf.items()}
    extra = {'a': [conv(x) for x in d['a']], 'g': [conv(x) for x in d['g']], 'C': d['C'], 'M': d['M']}
    return sd, rows, extra


class Stair:
    """Linear relations among the unknowns over the fraction field; records every pivot divided by."""

    def __init__(self, sd, rows):
        self.sd = sd; self.rows = rows
        self.sub = {}          # unknown -> {unknown: coeff} (solved form)
        self.pivots = []       # (description, factored pivot)

    def reduce(self, lf):
        """substitute the solved unknowns into the linear form lf (dict)"""
        out = {}
        todo = dict(lf)
        while todo:
            u, c = todo.popitem()
            if u in self.sub:
                for v, cv in self.sub[u].items():
                    todo[v] = sp.cancel(todo.get(v, 0) + c * cv)
                    if todo[v] == 0:
                        del todo[v]
            else:
                out[u] = sp.cancel(out.get(u, 0) + c)
                if out[u] == 0:
                    del out[u]
        return out

    def row(self, eq, off):
        return self.reduce(self.rows[(eq, off)])

    def solve(self, lf, u, why=''):
        """use lf = 0 to solve for u; lf must be reduced"""
        lf = self.reduce(lf)
        p = lf[u]
        self.pivots.append((why + ' solve ' + u, sp.factor(p)))
        new = {v: sp.cancel(-c / p) for v, c in lf.items() if v != u}
        # back-substitute into existing relations
        for w in list(self.sub):
            if u in self.sub[w]:
                c = self.sub[w].pop(u)
                for v, cv in new.items():
                    self.sub[w][v] = sp.cancel(self.sub[w].get(v, 0) + c * cv)
                    if self.sub[w][v] == 0:
                        del self.sub[w][v]
        self.sub[u] = new

    def show(self, lf, cut=300):
        if not lf:
            return '0'
        out = []
        for u in sorted(lf):
            s = str(sp.factor(lf[u]))
            out.append('%s * [%s]' % (u, s if len(s) < cut else '%d chars' % len(s)))
        return '  +  '.join(out)
