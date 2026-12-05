"""Referee spot checks of X87's exponent faces (zeros.md "Bounds on the two orders", poles.md "Unbounded tilt") with
M23's engine lineage, at integer exponents.

Chart: k = t, D t = nu l t, x = -sigma = X t^a + x0, l = k'/(nu k) = Y t^b + l0, Riccati fixes tau (X87's
"eliminated" chart).  Q2 = level-3 row, C32 = level-4 row.  At a zero of kappa the face is the lowest power of t, at a
pole the highest.  Profile constants are random rationals (they must not enter these faces: checked with two seeds).

Usage: swarm/sw run X87 swarm/X87/review/m23_order_spot.py
"""
import random
import sys

sys.path.insert(0, "swarm/M23")
import sympy as sp  # noqa: E402
from flint import fmpq, fmpq_mpoly_ctx, Ordering  # noqa: E402
from engine_p import EngineP  # noqa: E402

LOWER = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2', 'I2', 'pp', 'I4', 'pp2']


class OrderChart(EngineP):
    def __init__(self, a, b, seed):
        r = random.Random(seed)
        names = ['L', 'nui', 'u', 'v', 't', 'nu', 'X', 'Y']
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        for k in LOWER + ['e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'x0', 'l0']:
            g[k] = self.ctx.constant(fmpq(r.choice([i for i in range(-9, 10) if i]), r.randint(1, 5)))
        self.relL = g['L'] * g['t'] - 1
        self.relnu = g['nui'] * g['nu'] - 1
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        t, L, nu = g['t'], g['L'], g['nu']
        mono = lambda e: t ** e if e >= 0 else L ** (-e)
        x = g['X'] * mono(a) + g['x0']
        l = g['Y'] * mono(b) + g['l0']
        td = self.red(nu * l * t)
        self.dtab = {'t': td, 'L': self.red(-L * L * td)}
        sig = self.red(-x)
        g['P0'] = self.red(nu * l - nu * sig)
        g['k0'] = t
        self.a, self.d, self.kap = L, t, t
        self.sig = sig
        self.b = self.red(t * sig)
        self.tau = self.red(g['I2'] - (self.dphi(sig) + nu * (1 + sig * sig + L ** 4)) * t * t / 2)
        self.nu, self.nui = nu, g['nui']
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def red(self, p):
        p = divmod(p, self.relL)[1]
        return divmod(p, self.relnu)[1]

    def dphi(self, p):
        out = self.zero
        dg = p.degrees()
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if dg[i] > 0:
                out = out + p.derivative(i) * dv
        return self.red(out)


def face(E, p, side):
    it, iL = E.idx['t'], E.idx['L']
    blocks = {}
    for m, c in p.to_dict().items():
        e = int(m[it]) - int(m[iL])
        mm = list(m); mm[it] = mm[iL] = 0
        blocks.setdefault(e, {})[tuple(mm)] = c
    e0 = min(blocks) if side == 'zero' else max(blocks)
    nu = sp.Symbol('nu')
    return e0, sp.factor(sp.sympify(str(E.ctx.from_dict(blocks[e0])).replace('^', '**')).subs('nui', 1 / nu))


def rows(a, b, seed):
    E = OrderChart(a, b, seed)
    E.setB()
    E.first_order()
    _, q2 = E.level(2)
    c3, _ = E.level(3)
    return E, q2, c3[2]


X, Y, T, nu = sp.symbols('X Y T nu')
cases = [('zero', -3, -3), ('zero', -4, -4), ('zero', -3, -4), ('zero', -4, -3), ('zero', -1, -3), ('zero', -2, -3),
         ('zero', 0, -3), ('pole', 3, 3), ('pole', 1, 1), ('pole', 3, 2), ('pole', 2, 3), ('pole', 1, 2)]
for side, a, b in cases:
    out = []
    for seed in (1, 2):
        E, q2, c32 = rows(a, b, seed)
        out.append((face(E, q2, side), face(E, c32, side)))
    assert out[0] == out[1], 'profile constants enter the face'
    (e2, f2), (e3, f3) = out[0]
    print(side, 'a=%d b=%d' % (a, b), ' Q2 power', e2, ':', f2)
    if a == b:
        g2 = sp.factor(sp.expand(f2).subs(X, T * Y))
        g3 = sp.factor(sp.expand(f3).subs(X, T * Y))
        common = sp.gcd(sp.numer(g2), sp.numer(g3))
        r2 = sp.Poly(sp.cancel(sp.numer(g2) / common), T)
        r3 = sp.Poly(sp.cancel(sp.numer(g3) / common), T)
        res = sp.factor(sp.resultant(r2.as_expr(), r3.as_expr(), T))
        formula = (a + 1) ** 3 * (5 * a + 2) ** 2 * (9 * a + 8) * (31 * a + 26) ** 2
        print('    C32 power', e3, '; gcd in T = X/Y:', sp.factor(common), '; cofactor resultant:', res,
              '; X87 resultant factor at this a:', formula)
print('ORDER_SPOT_CHECKS_DONE')
