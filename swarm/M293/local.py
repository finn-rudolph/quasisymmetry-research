"""M293. Local formal series at a logarithmic place with divergent spin, ratio r=-1, in X151's spin chart
(z=t/(nk), x=JnX, p=JnV, T=gU/(nz), D=-Jn(V-X) z d/dz), with shear H=j2/n free and the cubic pairs active.

Constraints (all exact identities on a cubic-first solution, X158 theorem.md (2)):
  Ric = Q = C = M = 0,
  N = b3 E3 + b1 E1 + b1' E1^-1 + b3' E3^-1,   D E_m = -m J n E_m,  E_m = z^-m exp(-m w),
  A = D N / n,
  B = -2 J n [ (V+2)(b1 E1 - 3 b3 E3) + (V-2)(b1' E1^-1 - 3 b3' E3^-1) ].
Engine: X151/spin_series.py (rows identical to X158's N, A, B: probe2.py).  g = t^2 is a rational number here
(real g: then b11 = 0 and c03 = c21 by reality of E and c30).
usage: local.py <g> <max order> [json out]
"""
import sys, json
sys.path.insert(0, "swarm/X151")
from spin_series import *
import sympy as sp


class Loc:
    def __init__(self, G, depth):
        a = self.a = Spin(0, 3, None, depth=depth)
        a.norm()
        G = fmpq(*map(int, str(G).split('/'))) if not isinstance(G, fmpq) else G
        self.G = G
        a.replace(dict(g=a.one*G, gi=a.one/G))
        a.gs = a.one*G
        a.gi = a.one/G
        g = a.g
        self.eqs = []       # (label, polynomial)
        self.log = []
        a.X.append(2*a.one); a.V.append(g['P']); a.U.append(g['P'])
        y = a.evaluate(1)
        assert not y['Ric']
        for k, j in [('Q', 'd'), ('C', 'H'), ('M', 'b20')]:
            if j == 'H':
                self.Hval = a.pivot(y[k], 'H')
            y = a.solve(y, k, j)
        self.N1 = y['C43']
        print('order 1: N_1 =', a.show(self.N1), '| A_1 =', a.show(y['C42']), '| B_1 =', a.show(y['Q4']), flush=True)
        assert not y['C42'] and not y['Q4']
        self.order = 1
        self.w = [a.zero]            # w_j, j>=1 ; delta/(1-delta)
        self.F = {c: [a.one] for c in (-3, -1, 1, 3)}
        self.beta = {-3: self.N1, -1: g['L'], 1: g['Y'], 3: g['Z']}
        self._harm(1)

    def _harm(self, i):
        """extend w and F to index i (needs X,V through order i)."""
        a = self.a
        dl = [a.zero] + [a.red(a.V[j] - a.X[j]) for j in range(1, i + 1)]
        while len(self.w) <= i:
            j = len(self.w)
            self.w.append(a.su([dl[j]] + [dl[m]*self.w[j - m] for m in range(1, j)]))
            for c, F in self.F.items():
                F.append(a.su(self.w[m]*F[j - m] for m in range(1, j + 1))*fmpq(c, j))

    def Fc(self, c, j):
        return self.F[c][j] if j >= 0 else self.a.zero

    def targets(self, i):
        """harmonic values of (z^4 N)_i, (z^6 A)_i, (z^6 B)_i; uses F up to index i-1 and V up to i-3."""
        a = self.a
        S, n = a.g['S'], a.g['nu']
        b = self.beta
        N = a.su([b[-3]*self.Fc(-3, i - 1), b[-1]*self.Fc(-1, i - 3), b[1]*self.Fc(1, i - 5), b[3]*self.Fc(3, i - 7)])
        A = a.red(S*a.su([-3*b[-3]*self.Fc(-3, i - 3), -b[-1]*self.Fc(-1, i - 5), b[1]*self.Fc(1, i - 7),
                          3*b[3]*self.Fc(3, i - 9)]))
        Vp = [a.V[0] + 2] + a.V[1:]
        Vm = [a.V[0] - 2] + a.V[1:]
        tot = a.zero
        for j in range(0, i + 1):
            if j >= len(a.V):
                break
            grow = a.su([b[-1]*self.Fc(-1, i - 5 - j), -3*b[-3]*self.Fc(-3, i - 3 - j)])
            dec = a.su([b[1]*self.Fc(1, i - 7 - j), -3*b[3]*self.Fc(3, i - 9 - j)])
            tot += Vp[j]*grow + Vm[j]*dec
        B = a.red(-2*S*n*tot)
        return N, A, B

    def step(self, free):
        """advance one order. free: dict var -> spare symbol name for unknowns that stay free at this order."""
        a = self.a
        i = self.order + 1
        a.extend()
        y = a.evaluate(i)
        for key, var in [('Ric', 'X'), ('Q', 'V'), ('C', 'U')]:
            cf = y[key].derivative(a.idx[var])
            if cf:
                y = a.solve(y, key, var, verbose=0)
            else:
                self.log.append((i, key, var, 'no pivot'))
                print('order', i, ': no pivot for', var, 'in', key, flush=True)
        # remaining unknowns of this order
        left = [v for v in 'XVU' if any(f.derivative(a.idx[v]) for f in y.values())
                or any(z[-1].derivative(a.idx[v]) for z in (a.X, a.V, a.U))]
        for v in left:
            assert v in free, (i, v, 'is free; give it a name')
            sub = {v: a.g[free[v]]}
            print('order', i, ': free', v, '->', free[v], flush=True)
            for arr in (a.X, a.V, a.U):
                arr[-1] = a.map(arr[-1], **sub)
            y = a.plug(y, sub)
        self.order = i
        self._harm(i)
        N, A, B = self.targets(i)
        out = {'Ric': y['Ric'], 'Q': y['Q'], 'C': y['C'], 'M': y['M'],
               'N': a.red(y['C43'] - N), 'A': a.red(y['C42'] - A), 'B': a.red(y['Q4'] - B)}
        for k, f in out.items():
            if f:
                self.eqs.append((f'{k}{i}', f))
        return out

    def substitute(self, sub):
        a = self.a
        a.replace(sub)
        self.eqs = [(k, a.map(f, **sub)) for k, f in self.eqs]
        self.eqs = [(k, f) for k, f in self.eqs if f]
        self.w = [a.map(f, **sub) for f in self.w]
        self.F = {c: [a.map(f, **sub) for f in F] for c, F in self.F.items()}
        self.beta = {c: a.map(f, **sub) for c, f in self.beta.items()}
        self.N1 = a.map(self.N1, **sub)
        self.Hval = a.map(self.Hval, **sub)

    def used(self, f):
        a = self.a
        return [a.names[j] for j, dg in enumerate(f.degrees()) if dg > 0]

    def linear_units(self):
        """eliminate every unknown that occurs in some equation linearly with a unit coefficient."""
        a = self.a
        prog = True
        while prog:
            prog = False
            for k, f in sorted(self.eqs, key=lambda kv: len(kv[1])):
                for v in self.used(f):
                    if v in ('S', 'nu', 'ni'):
                        continue
                    cf = f.derivative(a.idx[v])
                    if cf.derivative(a.idx[v]) or any(u not in ('S', 'nu', 'ni') for u in self.used(cf)):
                        continue
                    try:
                        val = a.pivot(f, v)
                    except AssertionError:
                        continue
                    print('eliminate', v, 'from', k, len(val), flush=True)
                    self.substitute({v: val})
                    self.sol = getattr(self, 'sol', []) + [(v, k, val)]
                    prog = True
                    break
                if prog:
                    break

    def report(self, maxlen=60):
        a = self.a
        for k, f in self.eqs:
            print('  ', k, len(f), self.used(f), a.show(f) if len(f) <= maxlen else '', flush=True)


if __name__ == '__main__':
    G = sys.argv[1]
    Lmax = int(sys.argv[2])
    loc = Loc(G, depth=Lmax)
    free = {2: {'X': 'A'}, 3: {'U': 'R', 'V': 'R'}}
    for i in range(2, Lmax + 1):
        out = loc.step(free.get(i, {}))
        print('order', i, 'residuals:', {k: len(f) for k, f in out.items() if f}, flush=True)
    print("--- raw equations:", [(k, len(f)) for k, f in loc.eqs])
    loc.linear_units()
    print("--- after eliminating linear unknowns with unit pivots"); loc.report(0)
