"""helpers to load a saved parametric core (rpar_core.py output) into python-flint over Q"""
import json, re
from flint import fmpq_mpoly_ctx, fmpq


class Core:
    def __init__(self, path):
        d = json.load(open(path))
        self.d = d
        self.names = d['names']
        self.C = fmpq_mpoly_ctx.get(self.names, 'degrevlex')
        self.env = {n: self.C.gen(i) for i, n in enumerate(self.names)}
        self.eqs = [self.parse(s) for s in d['equations']]
        self.chi_xxy = self.parse(d['chi_xxy']); self.chi_xxz = self.parse(d['chi_xxz'])

    def parse(self, s):
        C = self.C
        return eval(re.sub(r'(\d+)/(\d+)', r'C.constant(Q(\1,\2))', s.replace('^', '**')), {'C': C, 'Q': fmpq}, self.env)

    def g(self, n):
        return self.env[n]

    def monic(self, e):
        return e * (1 / e.leading_coefficient())

    def coeffs_in(self, e, var):
        j = self.names.index(var); out = {}
        for m, c in e.to_dict().items():
            mm = list(m); i = mm[j]; mm[j] = 0
            out.setdefault(i, {})[tuple(mm)] = c
        return {i: self.C.from_dict(dd) for i, dd in out.items()}

    def deg(self, e, var):
        return int(e.degrees()[self.names.index(var)]) if e else -1

    def distinct(self, eqs):
        uniq = []
        for e in eqs:
            en = self.monic(e)
            if not any(en == u for u in uniq):
                uniq.append(en)
        return uniq

    def show(self, f, cap=14):
        c, fl = f.factor()
        return [(str(g) if len(g) <= cap else f'<{len(g)} terms, deg {g.total_degree()}>', int(k)) for g, k in fl]
