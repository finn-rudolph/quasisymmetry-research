"""M293. The local system of local.py with g = t^2 SYMBOLIC and, optionally, without the reality reductions
(b11 and c03 free: a general complex place, profiles treated as complex unknowns).

Pivots that are polynomials in g are inverted with formal inverse symbols y_k (rule q_k(g) y_k = 1).  Every such
q_k is recorded: its roots are the exceptional values of g, to be treated on their own.
Final step: a Groebner basis over Q (Singular) of the leftover equations with all relations and the guard H != 0.
"""
import sys
sys.path.insert(0, "swarm/X151"); sys.path.insert(0, "swarm/M293")
from spin_series import *
from local import Loc
import sympy as sp

gS, nuS = sp.Symbol('g'), sp.Symbol('nu')


class Place(Spin):
    """Spin(case=0) with spare symbols y0.. and optional free b11, c03."""

    def __init__(self, depth, real=True, nspare=30):
        r, F = load(3)
        self.case = 0
        self.fast = False
        self.rows = {}
        self.spare = [f"y{i}" for i in range(nspare)]
        self.names = names = ["S", "nu", "ni", "g", "gi", "X", "V", "U", "d", "W", "H", "P", "Z", "A", "L", "Y", "R",
                              "D", "E"] + self.spare + r.names[r.idx['b20']:]
        self.ctx = c = fmpq_mpoly_ctx.get(names)
        self.g = g = dict(zip(names, c.gens()))
        self.idx = {s: i for i, s in enumerate(names)}
        self.zero = c.constant(0)
        self.one = c.constant(1)
        n, ni, S, g0, gi = (g[j] for j in ('nu', 'ni', 'S', 'g', 'gi'))
        self.rules = [S**2 + 1, n*ni - 1]
        self.invq = [(gS, 'gi', g0)]
        self.base = {'S', 'nu', 'ni', 'g', 'gi'}
        self.rho = rho = -fmpq(1)
        self.gs, self.gi = g0, gi
        b02 = g['b20'] + fmpq(1, 2) + rho + (1 + 4*rho)*g0
        if not real:
            b02 = b02 + S*g['b11']
        self.const = dict(pp=2 - 4*g['b20'] + 2*b02 - g['d'], b02=b02, I2=g["W"]*ni, j2=g["H"]*n)
        if real:
            self.const.update(b11=self.zero, c03=g["c21"])
        self.jnames = ['x'] + [f"{s}{i}" for s in "PT" for i in range(9)]
        self.jw = [0] + [0]*9 + [1]*9
        self.sub = {j: self.idx[q] for j, q in enumerate(r.names) if q in self.idx}
        self.wt = dict(Q=2, C=3, M=2, C42=6, C43=4, Q4=6, N=4, A=6, B=6)
        for name, f in F.items():
            if name not in self.wt:
                continue
            tab = defaultdict(dict)
            for mon, val in f.to_dict().items():
                w = int(mon[r.idx['k']] - mon[r.idx['ki']])
                assert not w % 2
                acc = self.wt[name] - w
                key = []
                exp = [0]*len(names)
                for i, power in enumerate(mon):
                    j = r.names[i]
                    if not power or j in ('k', 'ki'):
                        continue
                    if j in self.jnames:
                        ix = self.jnames.index(j)
                        key.extend([ix]*int(power))
                        acc -= self.jw[ix]*int(power)
                    else:
                        exp[self.sub[i]] = int(power)
                if acc > depth:
                    continue
                u = tab[(tuple(key), acc, w)]
                m = tuple(exp)
                u[m] = u.get(m, 0) + val
            blocks = {}
            for (key, acc, w), v in tab.items():
                scale = (g0*ni**2)**(w//2) if w >= 0 else (gi*n**2)**(-w//2)
                f = self.map(c.from_dict(v)*scale, **self.const)
                if f:
                    assert acc >= 0, (name, acc, f)
                    blocks[key, acc] = blocks.get((key, acc), self.zero) + f
            self.rows[name] = blocks
        self.X = [self.one]
        self.V = [(rho + 1)*self.one]
        self.U = [self.one]
        # inverse symbols: (sympy polynomial q(g), symbol name, ring element q).  gi is the inverse symbol of g.
        for nm in ('X', 'V', 'U'):
            setattr(self, nm, [self.canon(f) for f in getattr(self, nm)])
        self.rows = {k: {j: self.canon(f) for j, f in h.items()} for k, h in self.rows.items()}

    def canon(self, p):
        """canonical form  Num(g, ...) * prod s^e  over the inverse symbols s, with q_s not dividing Num if e > 0."""
        p = self.red(p)
        if not p:
            return self.zero
        degs = p.degrees()
        for q, name, qr in self.invq:
            ix = self.idx[name]
            e = int(degs[ix])
            if not e:
                continue
            rev = {}
            for mon, c in p.to_dict().items():
                m = list(mon); m[ix] = e - int(m[ix])
                rev[tuple(m)] = c
            pr = self.ctx.from_dict(rev)
            sub = [self.g[nm] for nm in self.names]
            sub[ix] = qr
            num = self.red(pr.compose(*sub))
            while e > 0:
                quo, rem = divmod(num, qr)
                if rem:
                    break
                num = quo
                e -= 1
            p = num*self.g[name]**e
            degs = p.degrees()
        return p

    def jets(self, N):
        """as Spin.jets, with every intermediate series coefficient in canonical form (keeps memory small)."""
        n, ni, S = (self.g[j] for j in ('nu', 'ni', 'S'))
        jn = S*n
        cs = lambda it: self.canon(sum(it, self.zero))
        P, T, V, X = self.V, self.U, [self.canon((y - x)*jn) for x, y in zip(self.X, self.V)], self.X
        env = [[self.canon(jn*x) for x in X]]
        for f, mul, w in [(P, jn, 0), (T, self.gs*ni, 1)]:
            f = [self.canon(mul*y) for y in f]
            for i in range(9):
                env.append(f)
                if i < 8:
                    f = [cs(V[j - t]*f[t]*(w - t) for t in range(j + 1)) for j in range(N + 1)]

        @lru_cache(maxsize=None)
        def prod(key, j):
            if not key:
                return self.one if not j else self.zero
            return cs(prod(key[:-1], j - i)*env[key[-1]][i] for i in range(j + 1) if env[key[-1]][i])

        def val(h, k):
            tot = self.zero
            for m, ((key, d), f) in enumerate(h.items()):
                if k >= d:
                    tot += f*prod(key, k - d)
                    if m % 200 == 199:
                        tot = self.canon(tot)
            return self.canon(tot)
        return prod, val

    def norm(self):
        y = {k: self.canon(f) for k, f in self.evaluate(0).items()}
        print("constant", [(j, len(f)) for j, f in y.items()], flush=True)
        p = self.gpivot(y["M"], "c30")
        print("c30", self.show(p), flush=True)
        self.replace(dict(c30=p))
        y = self.plug(y, dict(c30=p))
        assert not any(y.values()), [(j, self.show(f)) for j, f in y.items() if f]

    def numer(self, p):
        """the numerator of a canonical element (inverse symbols set to one after canon)."""
        p = self.canon(p)
        sub = [self.g[nm] for nm in self.names]
        for q, name, qr in self.invq:
            sub[self.idx[name]] = self.one
        return self.red(p.compose(*sub))

    def map(self, f, **sub):
        if not f:
            return self.zero
        return self.canon(f.compose(*[sub.get(j, self.g[j]) for j in self.names]))

    # ---- conversion and inverses of elements that depend on g only
    def env(self):
        e = dict(ni=1/nuS, S=sp.I)
        for q, name, qr in self.invq:
            e[name] = 1/q
        return e

    def sy(self, z):
        return coeff(self, z, self.env())

    def show(self, z):
        if not z:
            return "0"
        return str(self.sy(z)) if len(z) < 140 else str(len(z)) + ' terms'

    def is_base(self, f):
        return all(self.names[j] in self.base for j, dg in enumerate(f.degrees()) if dg > 0)

    def from_gpoly(self, q):
        """sympy polynomial in g with Gaussian rational coefficients -> ring element."""
        out = self.zero
        P = sp.Poly(sp.expand(q), gS)
        for (k,), cf in P.terms():
            re, im = sp.re(cf), sp.im(cf)
            out += (fmpq(int(re.p), int(re.q)) + fmpq(int(im.p), int(im.q))*self.g['S'])*self.g['g']**k
        return self.red(out)

    def ginv(self, c):
        """inverse of a nonzero element of the base ring; None if c is zero there."""
        assert self.is_base(c), 'pivot depends on more than g'
        e = sp.factor(sp.together(self.sy(c)), gaussian=True)
        if e == 0:
            return None
        num, den = sp.fraction(e)
        out = self.one
        for part, sign in ((num, 1), (den, -1)):
            const, facs = sp.factor_list(part, gS, nuS, gaussian=True)
            const = sp.nsimplify(const)
            re, im = sp.re(const), sp.im(const)
            cc = fmpq(int(re.p), int(re.q)) + fmpq(int(im.p), int(im.q))*self.g['S']
            cinv = (fmpq(int(re.p), int(re.q)) - fmpq(int(im.p), int(im.q))*self.g['S'])/fmpq(int((re**2 + im**2).p), int((re**2 + im**2).q))
            out = out*(cinv if sign == 1 else cc)
            for q, m in facs:
                m = int(m)
                if q == nuS:
                    out = out*(self.g['ni'] if sign == 1 else self.g['nu'])**m
                elif q == gS:
                    out = out*(self.g['gi'] if sign == 1 else self.g['g'])**m
                else:
                    assert q.free_symbols == {gS}, q
                    if sign == 1:
                        out = out*self.g[self.inverse_symbol(q)]**m
                    else:
                        out = out*self.from_gpoly(q)**m
        out = self.canon(out)
        assert self.canon(out*c) == self.one, 'inverse check'
        return out

    def inverse_symbol(self, q):
        q = sp.expand(q)
        for p, name, qr in self.invq:
            if sp.expand(p - q) == 0:
                return name
        name = self.spare[len(self.invq)]
        self.invq.append((q, name, self.from_gpoly(q)))
        self.base.add(name)
        print('   new inverse symbol', name, 'for', q, flush=True)
        return name

    def gpivot(self, f, v):
        """solve f = 0 for v when f is linear in v with a base coefficient; None if not possible."""
        cf = self.canon(f.derivative(self.idx[v]))
        if not cf or cf.derivative(self.idx[v]) or not self.is_base(cf):
            return None
        iv = self.ginv(cf)
        if iv is None:
            return None
        return self.canon(-(f - self.g[v]*cf)*iv)


class LocG(Loc):
    def __init__(self, depth, real=True):
        a = self.a = Place(depth, real=real)
        self.real = real
        a.norm()
        g = a.g
        self.eqs = []
        self.log = []
        self.sol = []
        a.X.append(2*a.one); a.V.append(g['P']); a.U.append(g['P'])
        y = a.evaluate(1)
        assert not y['Ric']
        for k, j in [('Q', 'd'), ('C', 'H'), ('M', 'b20')]:
            val = a.gpivot(y[k], j)
            assert val is not None, (k, j)
            if j == 'H':
                self.Hval = val
            print('order 1: solve', k, j, a.show(val), flush=True)
            sub = {j: val}
            a.replace(sub)
            y = a.plug(y, sub)
        y = {k: a.canon(f) for k, f in y.items()}
        self.N1 = y['C43']
        print('order 1: N_1 =', a.show(self.N1), '| A_1 =', a.show(y['C42']), '| B_1 =', a.show(y['Q4']), flush=True)
        assert not y['C42'] and not y['Q4'] and not y['Q'] and not y['C'] and not y['M']
        self.order = 1
        self.w = [a.zero]
        self.F = {c: [a.one] for c in (-3, -1, 1, 3)}
        self.beta = {-3: self.N1, -1: g['L'], 1: g['Y'], 3: g['Z']}
        self.params = ['A', 'R', 'D', 'E']       # names for free series coefficients, in order of appearance
        self.nfree = 0
        self._harm(1)

    def _set(self, y, sub):
        a = self.a
        for arr in (a.X, a.V, a.U):
            arr[-1] = a.map(arr[-1], **sub)
        return a.plug(y, sub)

    def step(self, free=None):
        a = self.a
        i = self.order + 1
        a.extend()
        y = a.evaluate(i)
        y = {k: a.canon(f) for k, f in y.items()}
        todo = ['X', 'V', 'U']
        prog = True
        while prog and todo:
            prog = False
            for key in ('Ric', 'Q', 'C'):
                for v in list(todo):
                    val = a.gpivot(y[key], v)
                    if val is not None:
                        y = self._set(y, {v: val})
                        todo.remove(v)
                        prog = True
                        break
                if prog:
                    break
        for v in todo:
            name = self.params[self.nfree]; self.nfree += 1
            print('order', i, ': coefficient', v, 'is free ->', name, flush=True)
            y = self._set(y, {v: a.g[name]})
        self.order = i
        self._harm(i)
        N, A, B = self.targets(i)
        out = {'Ric': y['Ric'], 'Q': y['Q'], 'C': y['C'], 'M': y['M'],
               'N': a.canon(y['C43'] - N), 'A': a.canon(y['C42'] - A), 'B': a.canon(y['Q4'] - B)}
        for k, f in out.items():
            if f:
                self.eqs.append((f'{k}{i}', f))
        return out

    def _harm(self, i):
        a = self.a
        dl = [a.zero] + [a.canon(a.V[j] - a.X[j]) for j in range(1, i + 1)]
        while len(self.w) <= i:
            j = len(self.w)
            self.w.append(a.canon(a.su([dl[j]] + [dl[m]*self.w[j - m] for m in range(1, j)])))
            for c, F in self.F.items():
                F.append(a.canon(a.su(self.w[m]*F[j - m] for m in range(1, j + 1))*fmpq(c, j)))

    def linear_units(self, keep=()):
        a = self.a
        prog = True
        while prog:
            prog = False
            for k, f in sorted(self.eqs, key=lambda kv: len(kv[1])):
                for v in self.used(f):
                    if v in a.base or v in keep:
                        continue
                    val = a.gpivot(f, v)
                    if val is None:
                        continue
                    print('eliminate', v, 'from', k, len(val), flush=True)
                    self.substitute({v: val})
                    self.sol.append((v, k, val))
                    prog = True
                    break
                if prog:
                    break
