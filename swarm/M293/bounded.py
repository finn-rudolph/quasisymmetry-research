"""M293. A bounded logarithmic pole of ratio r = -3/4 (third harmonic of top order, N ~ k^4) with shear, in X151's
bounded chart  h = 1/K,  x = J n X,  p = J n V,  T = U/n,  D = -2 J n (V - X) h d/dh,  X_0 = 1, V_0 = 1 + r, U_0 = Z.
Series in h^(1/3) (index j <-> h^(j/3); the Riccati resonance is at h^(4/3)).  Constraints as in local.py:
  Ric = Q = C = M = 0,  N = sum b_m E_m,  A = D N / n,  B = -2 J n [(V+2)(b1 E1 - 3 b3 E3) + (V-2)(b1'/E1 - 3 b3'/E3)],
with E_m = h^(m/(2r)) exp(...),  D E_m = -m J n E_m.   Weights in h: Q, C, M: 1;  N: 2;  A, B: 3.
A partner (ordinary pole of k) pins the profile numbers d and H; then the system is tested for consistency.
usage: bounded.py <max order in h> [d=<q>] [H=<q>] [timeout=<s>]
"""
import sys
sys.path.insert(0, "swarm/X151"); sys.path.insert(0, "swarm/M293")
from spin_series import *
import sympy as sp
from loc2 import Eng, Loc2, nuS

DEN = 3
RHO = fmpq(-3, 4)


class BEng(Eng):
    def __init__(self, depth, pins=None, real=True, nspare=12):
        r, F = load(3)
        self.case = 0; self.fast = False; self.rows = {}
        self.den = DEN
        self.alg = None
        self.spare = [f"y{i}" for i in range(nspare)]
        self.names = names = ["S", "nu", "ni", "X", "V", "U", "d", "W", "H", "P", "Z", "A", "L", "Y", "R",
                              "D", "E"] + self.spare + r.names[r.idx['b20']:]
        self.ctx = c = fmpq_mpoly_ctx.get(names)
        self.g = g = dict(zip(names, c.gens()))
        self.idx = {s: i for i, s in enumerate(names)}
        self.zero = c.constant(0); self.one = c.constant(1)
        n, ni, S = (g[j] for j in ('nu', 'ni', 'S'))
        self.rules = [S**2 + 1, n*ni - 1]
        b02 = g['b20'] + fmpq(1, 2) + RHO
        self.const = dict(pp=2 - 4*g['b20'] + 2*b02 - g['d'], b11=self.zero, b02=b02, c03=g["c21"], I2=g["W"]*ni,
                          j2=g["H"]*n)
        for k, v in (pins or {}).items():
            self.const[k] = self.one*v
        self.const = {k: self.map(v, **self.const) if hasattr(v, 'compose') else v for k, v in self.const.items()}
        self.jnames = ['x'] + [f"{s}{i}" for s in "PT" for i in range(9)]
        self.sub = {j: self.idx[q] for j, q in enumerate(r.names) if q in self.idx}
        self.wt = dict(Q=1, C=1, M=1, C42=3, C43=2, Q4=3)
        for name, f in F.items():
            if name not in self.wt:
                continue
            tab = defaultdict(dict)
            for mon, val in f.to_dict().items():
                w = int(mon[r.idx['k']] - mon[r.idx['ki']])
                assert not w % 2
                acc = self.wt[name] - w//2
                if acc > depth:
                    continue
                key = []
                exp = [0]*len(names)
                for i, power in enumerate(mon):
                    j = r.names[i]
                    if not power or j in ('k', 'ki'):
                        continue
                    if j in self.jnames:
                        key.extend([self.jnames.index(j)]*int(power))
                    else:
                        exp[self.sub[i]] = int(power)
                assert acc >= 0, (name, acc)
                u = tab[(tuple(key), acc*DEN)]
                m = tuple(exp)
                u[m] = u.get(m, 0) + val
            self.rows[name] = {j: self.map(c.from_dict(v), **self.const) for j, v in tab.items()}
            self.rows[name] = {j: f for j, f in self.rows[name].items() if f}
        self.X = [self.one]
        self.V = [(RHO + 1)*self.one]
        self.U = [g['Z']]
        self.base = {'S', 'nu', 'ni'}

    def jets(self, N):
        n, ni, S = (self.g[j] for j in ('nu', 'ni', 'S'))
        jn = S*n
        P, T, V, X = self.V, self.U, [self.red(-2*(y - x)*jn) for x, y in zip(self.X, self.V)], self.X
        env = [[jn*x for x in X]]
        for f, mul in [(P, jn), (T, ni)]:
            f = [self.red(mul*y) for y in f]
            for i in range(9):
                env.append(f)
                if i < 8:
                    f = [self.su(V[j - t]*f[t]*fmpq(t, DEN) for t in range(j + 1)) for j in range(N + 1)]

        @lru_cache(maxsize=None)
        def prod(key, j):
            if not key:
                return self.one if not j else self.zero
            return self.su(prod(key[:-1], j - i)*env[key[-1]][i] for i in range(j + 1) if env[key[-1]][i])

        def val(h, k):
            return self.su(f*prod(key, k - d) for (key, d), f in h.items() if k >= d)
        return prod, val

    def ricc(self, N):
        X, V, U = self.X, self.V, self.U
        ni = self.g['ni']
        res = self.su(-2*(V[N - i] - X[N - i])*X[i]*fmpq(i, DEN) - X[i]*X[N - i] for i in range(N + 1))
        if not N:
            res += 1
        if N == 2*DEN:
            res -= 1
        if N >= DEN:
            res += 2*U[N - DEN]*ni**2
        return self.red(res)

    def ginv(self, c):
        c = self.red(c)
        if not c:
            return None
        e = sp.expand(self.sy(c))
        P = sp.Poly(sp.expand(e*nuS**40), nuS)
        terms = P.terms()
        assert len(terms) == 1, ('pivot is not a monomial in nu', e)
        (k,), cg = terms[0]
        k -= 40
        inv = sp.nsimplify(1/cg)
        re, im = sp.re(inv), sp.im(inv)
        out = (fmpq(int(re.p), int(re.q)) + fmpq(int(im.p), int(im.q))*self.g['S'])*(self.g['ni']**k if k >= 0 else self.g['nu']**(-k))
        out = self.red(out)
        assert self.red(out*c) == self.one
        return out


class BLoc(Loc2):
    def __init__(self, depth, pins=None, verbose=1):
        a = self.a = BEng(depth, pins=pins)
        self.den = DEN
        g = a.g
        self.eqs, self.sol, self.freed = [], [], []
        self.names_free = ['A', 'R', 'D'] + a.spare
        self.verbose = verbose
        self.order = 0
        self.w = [a.zero]
        self.F = {c: [a.one] for c in (-3, -1, 1, 3)}
        self.N1 = None; self.Hval = None
        self.beta = {-3: None, -1: g['L'], 1: g['Y'], 3: g['E']}
        y = a.evaluate(0)
        self.lead = dict(y)
        for k, f in y.items():
            if k in ('Q', 'C', 'M', 'C42', 'Q4') and f:
                self.eqs.append((f'{k}0' if k in 'QCM' else ('A0' if k == 'C42' else 'B0'), f))
        self.beta[-3] = y['C43']

    def _harm(self, i):
        """w = 1/(1 + delta/r) - 1, delta = V - X - r;  E_m = h^(m/(2r)) exp((m/(2r)) sum DEN w_j h^(j/DEN) / j)."""
        a = self.a
        dl = [a.zero] + [a.red((a.V[j] - a.X[j])/RHO) for j in range(1, i + 1)]      # delta/r
        while len(self.w) <= i:
            j = len(self.w)
            # (1 + dl) (1 + w) = 1  ->  w_j = -dl_j - sum_{m=1}^{j-1} dl_m w_{j-m}
            self.w.append(a.su([-dl[j]] + [-dl[m]*self.w[j - m] for m in range(1, j)]))
            for c, F in self.F.items():
                e = fmpq(-c)/(2*RHO)            # growing exponentials: c = -3, -1  <->  m = 3, 1
                F.append(a.su(self.w[m]*F[j - m] for m in range(1, j + 1))*(e*DEN/j))

    def shift(self, c):
        """index shift of h^2 E: E_m = h^(m/(2r)), m = -c."""
        e = fmpq(-c)/(2*RHO)                     # exponent of h in E
        return int((2 + e)*DEN)

    def targets(self, i):
        a = self.a
        S, n = a.g['S'], a.g['nu']
        b = self.beta
        sN = {c: self.shift(c) for c in b}                    # h^2 N
        sA = {c: sN[c] + DEN for c in b}                      # h^3 A, h^3 B
        N = a.su(b[c]*self.Fc(c, i - sN[c]) for c in b)
        A = a.red(S*a.su(c*b[c]*self.Fc(c, i - sA[c]) for c in b))       # D E = -m J n E, m = -c
        Vp = [a.V[0] + 2] + a.V[1:]
        Vm = [a.V[0] - 2] + a.V[1:]
        tot = a.zero
        for j in range(0, min(i, len(a.V) - 1) + 1):
            grow = a.su([b[-1]*self.Fc(-1, i - sA[-1] - j), -3*b[-3]*self.Fc(-3, i - sA[-3] - j)])
            dec = a.su([b[1]*self.Fc(1, i - sA[1] - j), -3*b[3]*self.Fc(3, i - sA[3] - j)])
            tot += Vp[j]*grow + Vm[j]*dec
        B = a.red(-2*S*n*tot)
        return N, A, B

    def step(self):
        a = self.a
        i = self.order + 1
        a.extend()
        y = a.evaluate(i)
        todo = ['X', 'V', 'U']
        prog = True
        while prog and todo:
            prog = False
            for key in ('Ric', 'Q', 'C'):
                for v in list(todo):
                    val = a.gpivot(y[key], v)
                    if val is not None:
                        sub = {v: val}
                        for arr in (a.X, a.V, a.U):
                            arr[-1] = a.map(arr[-1], **sub)
                        y = a.plug(y, sub)
                        todo.remove(v); prog = True
                        break
                if prog:
                    break
        for v in todo:
            name = self.names_free[len(self.freed)]
            self.freed.append((name, v, i))
            if self.verbose:
                print('index', i, '(h^%s)' % fmpq(i, DEN), ': coefficient', v, 'is free ->', name, flush=True)
            sub = {v: a.g[name]}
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


if __name__ == '__main__':
    L = int(sys.argv[1])
    pins, timeout = {}, 600
    for s in sys.argv[2:]:
        k, v = s.split('=')
        if k == 'timeout':
            timeout = int(v)
        else:
            pins[k] = fmpq(*map(int, v.split('/'))) if '/' in v else fmpq(int(v))
    loc = BLoc(L, pins=pins)
    a = loc.a
    print('pins', pins)
    print('order 0:', {k: a.show(f) for k, f in loc.lead.items()}, flush=True)
    for i in range(1, L*DEN + 1):
        out = loc.step()
        print('index', i, 'residuals:', {k: len(f) for k, f in out.items() if f}, flush=True)
        if i <= DEN:
            for k, f in out.items():
                if f and len(f) < 30:
                    print('    ', k, a.show(f), flush=True)
    print('free coefficients:', loc.freed, flush=True)
    loc.Hval = a.g['nu']          # guard: nu != 0 only
    loc.linear_units()
    loc.report()
    loc.groebner(None, timeout=timeout)
