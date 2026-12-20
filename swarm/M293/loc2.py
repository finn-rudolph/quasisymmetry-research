"""M293. General slice engine for the ratio -1 divergent-spin place with shear and cubic pairs.

 * g = t^2 a rational number, or a root of an irreducible q(g) over Q (number field Q[g]/(q));
 * series in z^(1/den) (den = 2 for the branch with exponent 3/2 at g = -1/4, den = 5 for 3/5 at g = -1);
 * coefficients that the equations leave free are kept as new unknowns automatically (resonances);
 * real = False: b11 and c03 are free (a general complex place; profiles as complex unknowns).

Index j of a series means the power z^(j/den).  Constraints as in local.py.
"""
import sys
sys.path.insert(0, "swarm/X151"); sys.path.insert(0, "swarm/M293")
from spin_series import *
import sympy as sp

gS, nuS = sp.Symbol('g'), sp.Symbol('nu')


class Eng(Spin):
    def __init__(self, depth, G=None, alg=None, real=True, den=1, nspare=12):
        r, F = load(3)
        self.case = 0
        self.fast = False
        self.rows = {}
        self.den = den
        self.delta = fmpq(1, den)
        self.spare = [f"y{i}" for i in range(nspare)]
        self.names = names = ["S", "nu", "ni", "g", "gi", "X", "V", "U", "d", "W", "H", "P", "Z", "A", "L", "Y", "R",
                              "D", "E"] + self.spare + r.names[r.idx['b20']:]
        self.ctx = c = fmpq_mpoly_ctx.get(names)
        self.g = g = dict(zip(names, c.gens()))
        self.idx = {s: i for i, s in enumerate(names)}
        self.zero = c.constant(0)
        self.one = c.constant(1)
        n, ni, S = (g[j] for j in ('nu', 'ni', 'S'))
        self.rules = [S**2 + 1, n*ni - 1]
        self.alg = alg
        if alg is not None:
            self.qpoly = sp.Poly(alg, gS)
            self.rules.append(self.from_gpoly(alg))
            g0 = g['g']
            gi = self.from_gpoly(sp.invert(gS, alg, gS))
        else:
            G = fmpq(*map(int, str(G).split('/'))) if not isinstance(G, fmpq) else G
            g0 = self.one*G
            gi = self.one/G
        self.gs, self.gi = g0, gi
        rho = -fmpq(1)
        b02 = g['b20'] + fmpq(1, 2) + rho + (1 + 4*rho)*g0
        if not real:
            b02 = b02 + S*g['b11']
        self.const = dict(pp=2 - 4*g['b20'] + 2*b02 - g['d'], b02=b02, I2=g["W"]*ni, j2=g["H"]*n)
        if real:
            self.const.update(b11=self.zero, c03=g["c21"])
        self.jnames = ['x'] + [f"{s}{i}" for s in "PT" for i in range(9)]
        self.jw = [0] + [0]*9 + [1]*9
        self.sub = {j: self.idx[q] for j, q in enumerate(r.names) if q in self.idx}
        self.wt = dict(Q=2, C=3, M=2, C42=6, C43=4, Q4=6)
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
                    blocks[key, acc*den] = blocks.get((key, acc*den), self.zero) + f
            self.rows[name] = blocks
        self.X = [self.one]
        self.V = [self.zero]
        self.U = [self.one]
        self.base = {'S', 'nu', 'ni'} | ({'g'} if alg is not None else set())

    def from_gpoly(self, q):
        out = self.zero
        P = sp.Poly(sp.expand(q), gS)
        for (k,), cf in P.terms():
            re, im = sp.re(cf), sp.im(cf)
            out += (fmpq(int(re.p), int(re.q)) + fmpq(int(im.p), int(im.q))*self.g['S'])*self.g['g']**k
        return out

    def sy(self, z):
        return coeff(self, z, dict(ni=1/nuS, S=sp.I))

    def show(self, z):
        if not z:
            return "0"
        return str(self.sy(z)) if len(z) < 140 else str(len(z)) + ' terms'

    def is_base(self, f):
        return all(self.names[j] in self.base for j, dg in enumerate(f.degrees()) if dg > 0)

    def ginv(self, c):
        """inverse of a base element (function of nu and of g in the number field); None if zero."""
        c = self.red(c)
        if not c:
            return None
        assert self.is_base(c)
        e = sp.expand(self.sy(c))
        # e = sum_k nu^k c_k(g): must be a single power of nu
        P = sp.Poly(sp.expand(e*nuS**40), nuS)
        terms = P.terms()
        assert len(terms) == 1, ('pivot is not a monomial in nu', e)
        (k,), cg = terms[0]
        k -= 40
        if self.alg is not None:
            inv = sp.invert(sp.Poly(cg, gS, extension=sp.I), sp.Poly(self.alg, gS, extension=sp.I)).as_expr()
        else:
            inv = 1/cg
            inv = sp.nsimplify(sp.simplify(inv))
        out = self.from_gpoly(sp.expand(inv))*(self.g['ni']**k if k >= 0 else self.g['nu']**(-k))
        out = self.red(out)
        assert self.red(out*c) == self.one, 'inverse check'
        return out

    def gpivot(self, f, v):
        cf = self.red(f.derivative(self.idx[v]))
        if not cf or cf.derivative(self.idx[v]) or not self.is_base(cf):
            return None
        iv = self.ginv(cf)
        return self.red(-(f - self.g[v]*cf)*iv)

    def ricc(self, N):
        X, V, U, q = self.X, self.V, self.U, self.den
        res = self.su(-(V[N - i] - X[N - i])*X[i]*fmpq(i, q) - X[i]*X[N - i] for i in range(N + 1))
        if not N:
            res += 1
        if N == 4*q:
            res -= self.g['nu']**4*self.gi**2
        if N >= q:
            res += 2*U[N - q]
        return self.red(res)

    def evaluate(self, N, chosen=None):
        prod, val = self.jets(N)
        out = {"Ric": self.ricc(N)}
        for k, f in self.rows.items():
            if chosen is None or k in chosen:
                out[k] = val(f, N)
        return out


class Loc2:
    """driver. frac: index of an allowed first fractional exponent (None: integer series)."""

    def __init__(self, depth, G=None, alg=None, real=True, den=1, verbose=1):
        a = self.a = Eng(depth, G=G, alg=alg, real=real, den=den)
        self.den = q = den
        self.real = real
        g = a.g
        self.eqs, self.sol, self.freed = [], [], []
        self.names_free = ['A', 'R', 'D', 'E', 'Z2', 'Z3'] + a.spare
        self.verbose = verbose
        # order 0
        y = a.evaluate(0)
        val = a.gpivot(y['M'], 'c30')
        self._subst({'c30': val})
        y = a.plug(y, {'c30': val})
        assert not any(y.values()), {k: a.show(f) for k, f in y.items() if f}
        self.order = 0
        self.w = [a.zero]
        self.F = {c: [a.one] for c in (-3, -1, 1, 3)}
        self.beta = {-3: None, -1: g['L'], 1: g['Y'], 3: g['Z']}
        self.N1 = None
        self.Hval = None

    def _subst(self, sub):
        a = self.a
        a.replace(sub)
        self.eqs = [(k, a.map(f, **sub)) for k, f in self.eqs]
        self.eqs = [(k, f) for k, f in self.eqs if f]
        if hasattr(self, 'w'):
            self.w = [a.map(f, **sub) for f in self.w]
            self.F = {c: [a.map(f, **sub) for f in F] for c, F in self.F.items()}
            self.beta = {c: (a.map(f, **sub) if f is not None else None) for c, f in self.beta.items()}
            if self.N1 is not None:
                self.N1 = a.map(self.N1, **sub)
            if self.Hval is not None:
                self.Hval = a.map(self.Hval, **sub)

    def _harm(self, i):
        a, q = self.a, self.den
        dl = [a.zero] + [a.red(a.V[j] - a.X[j]) for j in range(1, i + 1)]
        while len(self.w) <= i:
            j = len(self.w)
            self.w.append(a.su([dl[j]] + [dl[m]*self.w[j - m] for m in range(1, j)]))
            for c, F in self.F.items():
                F.append(a.su(self.w[m]*F[j - m] for m in range(1, j + 1))*fmpq(c*q, j))

    def Fc(self, c, j):
        return self.F[c][j] if j >= 0 else self.a.zero

    def targets(self, i):
        a, q = self.a, self.den
        S, n = a.g['S'], a.g['nu']
        b = self.beta
        N = a.su([b[-3]*self.Fc(-3, i - q), b[-1]*self.Fc(-1, i - 3*q), b[1]*self.Fc(1, i - 5*q), b[3]*self.Fc(3, i - 7*q)])
        A = a.red(S*a.su([-3*b[-3]*self.Fc(-3, i - 3*q), -b[-1]*self.Fc(-1, i - 5*q), b[1]*self.Fc(1, i - 7*q),
                          3*b[3]*self.Fc(3, i - 9*q)]))
        Vp = [a.V[0] + 2] + a.V[1:]
        Vm = [a.V[0] - 2] + a.V[1:]
        tot = a.zero
        for j in range(0, min(i, len(a.V) - 1) + 1):
            grow = a.su([b[-1]*self.Fc(-1, i - 5*q - j), -3*b[-3]*self.Fc(-3, i - 3*q - j)])
            dec = a.su([b[1]*self.Fc(1, i - 7*q - j), -3*b[3]*self.Fc(3, i - 9*q - j)])
            tot += Vp[j]*grow + Vm[j]*dec
        B = a.red(-2*S*n*tot)
        return N, A, B

    def step(self, allow=True):
        """advance one index.  allow=False: no new free coefficient may appear (then X=V=U=0 is imposed if the
        homogeneous system is nonsingular)."""
        a, q = self.a, self.den
        i = self.order + 1
        a.extend()
        y = a.evaluate(i)
        todo = ['X', 'V', 'U']
        if i == q:
            # order one: X_1 from Riccati; V_1 = U_1 = P (Riccati at order two); Q, C, M then give d, H, b20
            sub = {'V': a.g['P'], 'U': a.g['P']}
            for arr in (a.X, a.V, a.U):
                arr[-1] = a.map(arr[-1], **sub)
            y = a.plug(y, sub)
            todo = ['X']
        prog = True
        while prog and todo:
            prog = False
            for key in (('Ric',) if i == q else ('Ric', 'Q', 'C')):
                for v in list(todo):
                    val = a.gpivot(y[key], v)
                    if val is not None:
                        sub = {v: val}
                        for arr in (a.X, a.V, a.U):
                            arr[-1] = a.map(arr[-1], **sub)
                        y = a.plug(y, sub)
                        todo.remove(v)
                        prog = True
                        break
                if prog:
                    break
        for v in todo:
            name = self.names_free[len(self.freed)]
            self.freed.append((name, v, i))
            if self.verbose:
                print('index', i, '(z^%s)' % fmpq(i, q), ': coefficient', v, 'is free ->', name, flush=True)
            sub = {v: a.g[name]}
            for arr in (a.X, a.V, a.U):
                arr[-1] = a.map(arr[-1], **sub)
            y = a.plug(y, sub)
        self.order = i
        if i == q:
            # order one: profile solve d, H, b20 (pivots are units); N_1 is the third-harmonic amplitude
            for k, j in [('Q', 'd'), ('C', 'H'), ('M', 'b20')]:
                val = a.gpivot(y[k], j)
                assert val is not None, (k, j)
                if j == 'H':
                    self.Hval = val
                self._subst({j: val})
                y = a.plug(y, {j: val})
            self.N1 = y['C43']
            self.beta[-3] = self.N1
            self.Hval = a.red(self.Hval)
        self._harm(i)
        if i < q:
            out = {k: f for k, f in y.items()}
            out = {('N' if k == 'C43' else 'A' if k == 'C42' else 'B' if k == 'Q4' else k): f for k, f in out.items()}
        else:
            N, A, B = self.targets(i)
            out = {'Ric': y['Ric'], 'Q': y['Q'], 'C': y['C'], 'M': y['M'],
                   'N': a.red(y['C43'] - N), 'A': a.red(y['C42'] - A), 'B': a.red(y['Q4'] - B)}
        for k, f in out.items():
            if f:
                self.eqs.append((f'{k}{i}', f))
        return out

    def used(self, f):
        a = self.a
        return [a.names[j] for j, dg in enumerate(f.degrees()) if dg > 0]

    PREFER = ['c12', 'I4', 'c21', 'c03', 'e40', 'e31', 'L', 'e22', 'e04', 'pp2', 'Y', 'Z', 'e13', 'b11']

    def linear_units(self, keep=()):
        """eliminate unknowns that occur linearly with a unit coefficient: the profile unknowns and pair amplitudes
        first (in the order PREFER), each from the smallest equation that allows it; then any other."""
        a = self.a
        prog = True
        while prog:
            prog = False
            cands = [v for v in self.PREFER] + [None]
            for want in cands:
                for k, f in sorted(self.eqs, key=lambda kv: len(kv[1])):
                    for v in self.used(f):
                        if v in a.base or v in keep or (want is not None and v != want):
                            continue
                        val = a.gpivot(f, v)
                        if val is None:
                            continue
                        if self.verbose:
                            print('eliminate', v, 'from', k, len(val), flush=True)
                        self._subst({v: val})
                        self.sol.append((v, k, val))
                        prog = True
                        break
                    if prog:
                        break
                if prog:
                    break

    def report(self):
        for k, f in self.eqs:
            print('  ', k, len(f), self.used(f), flush=True)

    def groebner(self, labels=None, timeout=600, order='dp', guard=True, show=True, extra=(), char=0):
        from qslib import singular
        import time
        a = self.a
        eqs = [(k, f) for k, f in self.eqs if labels is None or k in labels]
        names = ['S', 'nu', 'ni'] + (['g'] if a.alg is not None else [])
        for k, f in eqs + [('H', self.Hval)]:
            for v in self.used(f):
                if v not in names:
                    names.append(v)
        vs = [{'S': 'Si'}.get(v, 'v' + v) for v in names] + ['zh']
        ix = [a.idx[v] for v in names]

        def tod(f):
            out = {}
            for mon, c in f.to_dict().items():
                assert all(e == 0 for j, e in enumerate(mon) if j not in ix), (mon,)
                out[tuple(int(mon[j]) for j in ix)] = c
            return out
        rel = [a.g['S']**2 + 1, a.g['nu']*a.g['ni'] - 1] + ([a.from_gpoly(a.alg)] if a.alg is not None else [])
        polys = [singular.poly(tod(f), vs[:-1]) for f in [f for _, f in eqs] + rel + list(extra)]
        if guard:
            polys += ['(' + singular.poly(tod(self.Hval), vs[:-1]) + ')*zh-1']
        if char:
            polys = [singular.poly(tod(f), vs[:-1], char) for f in [f for _, f in eqs] + rel + list(extra)] + polys[len(eqs) + len(rel) + len(extra):]
        script = singular.ring(char, vs, order) + '\nideal I = ' + ',\n'.join(polys) + ';\noption(redSB);\nideal G = std(I);\n'
        script += singular.emit('dim', 'dim(G)') + singular.emit('size', 'size(G)') + singular.emit('G', 'G')
        t0 = time.time()
        run = singular.run(script, timeout=timeout, max_rss_gb=2.5)
        if not run.ok:
            print('Singular NOT OK:', run.summary(), flush=True)
            return None
        G = run.values['G']
        if show:
            print('variables', vs, '| equations', [k for k, _ in eqs], '| %.1f s' % (time.time() - t0), flush=True)
            print('dim', run.values['dim'], 'size', run.values['size'], flush=True)
            print('UNIT' if G.strip() == '1' else 'BASIS ' + (G if len(G) < 2500 else G[:2500] + ' ...'), flush=True)
        return G


if __name__ == '__main__':
    # usage: loc2.py <g | alg:<poly in g>> <max order in z> [den=<d>] [complex] [keep=..] [timeout=..] [noguard]
    spec = sys.argv[1]
    Lz = int(sys.argv[2])
    opt = dict(den=1, real=True)
    labels, timeout, guard = None, 600, True
    for s in sys.argv[3:]:
        if s.startswith('den='):
            opt['den'] = int(s[4:])
        if s == 'complex':
            opt['real'] = False
        if s.startswith('keep='):
            labels = s[5:].split(',')
        if s.startswith('timeout='):
            timeout = int(s[8:])
        if s == 'noguard':
            guard = False
    if spec.startswith('alg:'):
        opt['alg'] = sp.sympify(spec[4:], locals=dict(g=gS))
    else:
        opt['G'] = spec
    loc = Loc2(Lz, **opt)
    for i in range(1, Lz*opt['den'] + 1):
        out = loc.step()
        print('index', i, 'residuals:', {k: len(f) for k, f in out.items() if f}, flush=True)
    a = loc.a
    print('H =', a.show(loc.Hval), '| N_1 =', a.show(loc.N1), '| free coefficients:', loc.freed, flush=True)
    loc.linear_units()
    loc.report()
    loc.groebner(labels, timeout=timeout, guard=guard)
