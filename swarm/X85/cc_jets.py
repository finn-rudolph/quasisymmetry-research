"""Undivided X28 pressure rows on a constant-curvature arc, before imposing Q2.

Run from the repository root with swarm/sw run X85 swarm/X85/cc_jets.py.
Weights on T_j are j for bounded T.  For an isotropic direction write
T = J P + h and keep the ordinary s-jets of h, with J^2 = -1.
"""

import argparse
import sys
from pathlib import Path

from flint import Ordering, fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'M141' / 'lane'))
from engine_hel import EngineHel


PROFILES = ('b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 j2 j4 I2 pp I4 pp2').split()
NEW = ('e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'pp2')


class CCJets(EngineHel):
    def __init__(self, chart='bounded', values=None, last=8, extra=()):
        self.chart = chart
        self.last = last
        self.cnames = PROFILES
        self.jets = [f'h{j}' for j in range(last + 1)]
        values = values or {}
        names = ['L', 'nui', 'J', 'k0', 'nu', 'x', *self.jets, 'u', 'v', *PROFILES, *extra]
        self.names = [n for n in names if n not in values and (chart == 'iso' or n != 'J')]
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.lex)
        self.g = dict(zip(self.names, self.ctx.gens()))
        self.idx = {n: i for i, n in enumerate(self.names)}
        self.one = self.ctx.constant(1)
        self.zero = self.ctx.constant(0)
        self.g.update({n: self.ctx.constant(v) for n, v in values.items()})
        g = self.g
        k, n, L, ni, x = [g[v] for v in ('k0', 'nu', 'L', 'nui', 'x')]
        self.rels = [L * k - 1, n * ni - 1]
        self.rels = [p for p in self.rels if not p.is_zero()]
        if chart == 'iso':
            self.rels.append(g['J']**2 + 1)
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u**2 + self.v**2
        self.T0 = g['h0'] + (g['J'] * x if chart == 'iso' else 0)
        self.C = self.red(n**2 * (1 - L**4) + 2 * n * L**2 * self.T0)
        self.dtab = {'x': x**2 + self.C}
        self.dtab.update({v: g[self.jets[j + 1]] for j, v in enumerate(self.jets[:-1])})
        self.a, self.d = L, k
        self.sig = -x * ni
        self.b = k * self.sig
        self.kap, self.tau = k, self.T0 + g['I2'] - n * L**2
        self.nu, self.nui = n, ni
        self.iota = {0: n, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def red(self, p):
        for r in self.rels:
            p = divmod(p, r)[1]
        return p

    def dphi(self, p):
        dg = p.degrees()
        if dg[self.idx[self.jets[-1]]] > 0:
            raise RuntimeError('T jet order exhausted')
        return self.red(sum((p.derivative(self.idx[v]) * dv for v, dv in self.dtab.items()
                             if dg[self.idx[v]] > 0), self.zero))

    def reconstruct(self, n):
        """EngineP recurrence, with the determinant convolved only at degree n-1."""
        V = self.V
        Z = self.q * self.bS[n-2]
        for j in range(1, n):
            Z -= j * self.dot(self.D(n-j), V[j])
        Z = self.red(Z) / n
        X = 2 * self.dphi(Z) + self.nu * self.T(Z) - self.GS[n]
        for j in range(1, (n-1)//2 + 1):
            X += self.iota[2*j] * self.q**j * self.T(V[n-2*j][2])
        for j in range(1, n):
            X += self.dot(self.D(j), self.F(n-j))
        X = self.red(X * self.a) / 2
        iu, iv = self.idx['u'], self.idx['v']
        det = self.zero
        for i in range(1, n):
            for j in range(1, n):
                m = n + 1 - i - j
                if 0 <= m < n:
                    A = [c.derivative(iu) for c in V[i]]
                    B = [c.derivative(iv) for c in V[j]]
                    F = self.F(m)
                    for l in range(3):
                        a, b = (l+1) % 3, (l+2) % 3
                        det += self.red(A[a]*B[b] - A[b]*B[a]) * F[l]
        H = self.red(self.S[n-1] - det - self.d * X.derivative(iu) + self.b * X.derivative(iv))
        Y = self.red(self.d * H.integral(iv))
        return [X, Y, Z]

    def weight_parts(self, p):
        """Group by (weight at bounded h, total h-jet degree). At h~P^t the weight is w+t*d."""
        groups = {}
        ids = [self.idx[v] for v in self.jets]
        for m, c in p.to_dict().items():
            w = int(m[self.idx['x']]) + sum(j*int(m[i]) for j, i in enumerate(ids))
            d = sum(int(m[i]) for i in ids)
            groups.setdefault((w, d), {})[m] = c
        return groups

    def top_bounded(self, p):
        groups = self.weight_parts(p)
        w = max(v[0] for v in groups)
        return w, sum((self.ctx.from_dict(terms) for (v, _), terms in groups.items() if v == w), self.zero)

    def bounded_limit(self, p):
        w, top = self.top_bounded(p)
        d = {'x': fmpq(1), **{v: fmpq(0) for v in self.jets[1:]}}
        return w, top.subs(d)

    def rows(self, nmax=4):
        self.setB()
        self.first_order()
        assert self.terminal(2).is_zero()
        for n in range(2, nmax + 1):
            c, qn = self.level(n)
            for j in range(2, n):
                yield (f'C{n}' if n == 3 else f'C{n}{j}'), c[j]
            yield f'Q{n}', qn


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chart', choices=['bounded', 'iso'], default='bounded')
    parser.add_argument('--nmax', type=int, default=4)
    args = parser.parse_args()
    E = CCJets(args.chart)
    for name, row in E.rows(args.nmax):
        w, p = E.bounded_limit(row)
        print(f'{name}: {len(row)} terms; bounded weight {w}; limit {p}', flush=True)
