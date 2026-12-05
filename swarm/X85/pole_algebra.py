"""Algebraicity and unbounded torsion from the undivided constant-curvature rows."""

import sympy as s
from flint import fmpq

from puiseux import symbols, tosym


class Reduced:
    def __init__(self, E, rows):
        self.E = E
        g = E.g
        self.rel = g['Ti']*g['h0']-1
        Q = rows['Q2']
        lead = Q.derivative(E.idx['h2'])
        assert lead == fmpq(8,3)*g['h0']
        self.acc = self.red(-fmpq(3,8)*g['Ti']*(Q-lead*g['h2']))
        self.dt = {v: E.dtab[v] for v in ['h0', 'x']}
        self.dt.update(h1=self.acc, Ti=-g['h1']*g['Ti']**2)
        sub = {v: g[v] for v in E.names}
        sub['h2'] = self.acc
        for j in range(3, 5):
            sub[f'h{j}'] = self.D(sub[f'h{j-1}'])
        row = rows['C3']
        assert all(row.degrees()[E.idx[v]] <= 0 for v in E.jets[5:])
        self.R = {'C3': self.red(row.compose(*(sub[v] for v in E.names)))}
        self.R['DC3'] = self.D(self.R['C3'])

    def red(self, p):
        return divmod(self.E.red(p), self.rel)[1]

    def D(self, p):
        E = self.E
        return self.red(sum((p.derivative(E.idx[v])*dv for v,dv in self.dt.items()), E.zero))

    def face(self, p, a, b, vals):
        E = self.E
        weights = {E.idx['x']:1, E.idx['h0']:a, E.idx['h1']:b, E.idx['Ti']:-a}
        dg = p.degrees()
        assert all(dg[E.idx[v]] <= 0 for v in E.jets[2:])
        values = symbols(E)
        values.update(vals)
        values['Ti'] = 1/values['h0']
        terms = p.to_dict()
        wt = {m:sum(int(m[i])*w for i,w in weights.items()) for m in terms}
        top = max(wt.values())
        pf = E.ctx.from_dict({m:c for m,c in terms.items() if wt[m] == top})
        return top, s.factor(tosym(E, pf, values))
