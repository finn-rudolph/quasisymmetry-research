"""Referee spot check of X87 zeros.md, "Finite limits", with M23's engine lineage.

Chart near a zero of kappa: k = t, D t = nu l t, with x = -sigma = A t^-2 + x0 + x1 t and l = k'/(nu k) =
B t^-2 + l0 + l1 t (A, B, x0, x1, l0, l1 symbolic constants), nu symbolic, all profile constants symbolic.  Riccati
fixes tau.  M23's recurrence (engine.py / engine_p.py, with engine_g0.py's beta3 for level 5) gives Q2, C32, Q3, C42,
C43, Q4.  For each row: the lowest power of t, and its coefficient, factored.  X87 claims orders -8, -10, -14, -16,
-14, -20, coefficients free of the profile constants and of x0, x1, l0, l1, with common factor
(A^2+1)((A+2B)^2+1), and Q2's coefficient nu^4 H (64B^2+24AB+A^2+1)/6.

Usage: swarm/sw run X87 swarm/X87/review/m23_zero_face.py
"""
import sys
import time

sys.path.insert(0, "swarm/M23")
import sympy as sp  # noqa: E402
from flint import fmpq, fmpq_mpoly_ctx, Ordering  # noqa: E402
from engine_p import EngineP  # noqa: E402
from engine_g0 import EngineG0  # noqa: E402

LOWER = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'I2', 'pp',
         'I4', 'pp2', 'j4']
GERM = ['A', 'B', 'x0', 'x1', 'l0', 'l1']


class ZeroChart(EngineP):
    def __init__(self, numeric=None):
        names = ['L', 'nui', 'u', 'v', 't', 'nu'] + GERM + LOWER
        self.names = names
        self.cnames = LOWER
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        if numeric:
            for k, val in numeric.items():
                g[k] = self.ctx.constant(fmpq(*val))
        self.relL = g['L'] * g['t'] - 1
        self.relnu = g['nui'] * g['nu'] - 1
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        t, L, nu = g['t'], g['L'], g['nu']
        x = g['A'] * L * L + g['x0'] + g['x1'] * t
        l = g['B'] * L * L + g['l0'] + g['l1'] * t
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

    Tinv3 = EngineG0.Tinv3

    def setB(self, B=None):
        EngineG0.setB(self, None)


def lowest(E, p):
    it, iL = E.idx['t'], E.idx['L']
    blocks = {}
    for m, c in p.to_dict().items():
        e = int(m[it]) - int(m[iL])
        mm = list(m); mm[it] = mm[iL] = 0
        blocks.setdefault(e, {})[tuple(mm)] = c
    e0 = min(blocks)
    return e0, E.ctx.from_dict(blocks[e0])


def main(top=3, numeric=None):
    t0 = time.time()
    E = ZeroChart(numeric)
    E.setB()
    E.first_order()
    rows = {}
    for n in range(2, top + 1):
        c, ode = E.level(n)
        for j in range(2, n):
            rows['C%d%d' % (n, j)] = c[j]
        rows['Q%d' % n] = ode
        print('level', n + 1, 'done %.0fs' % (time.time() - t0), flush=True)
    A, B, nu = sp.symbols('A B nu')
    H = (A ** 2 + 1) * ((A + 2 * B) ** 2 + 1)
    faces = {}
    for name in [nm for nm in ('Q2', 'C32', 'Q3', 'C42', 'C43', 'Q4') if nm in rows]:
        e0, co = lowest(E, rows[name])
        used = {E.names[i] for i, d in enumerate(co.degrees()) if d > 0}
        expr = sp.sympify(str(co).replace('^', '**')).subs('nui', 1 / nu)
        expr = sp.factor(expr)
        faces[name] = expr
        print(name, 'lowest power', e0, ' generators in coefficient', sorted(used), ' divisible by H:',
              sp.rem(sp.numer(sp.together(expr)), sp.expand(H), A) == 0 if True else None)
        print('   ', expr)
    q2 = faces['Q2']
    print('Q2 face / (nu^4 H (64B^2+24AB+A^2+1)/6) =', sp.simplify(q2 / (nu ** 4 * H * (64 * B ** 2 + 24 * A * B + A ** 2 + 1) / 6)))
    cof = [sp.cancel(faces[n] / H) for n in faces]
    nums = [sp.numer(sp.together(c)) for c in cof]
    G = sp.groebner([sp.expand(c) for c in nums], B, A, nu, order='lex')
    print('cofactors of', list(faces), 'after dividing by H: lex basis (B > A > nu):', [sp.factor(g) for g in G.exprs])
    print('done %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    import random
    if len(sys.argv) > 1:
        r = random.Random(int(sys.argv[1]))
        num = {k: (r.choice([i for i in range(-9, 10) if i]), r.randint(1, 5)) for k in LOWER + ['x1', 'l1']}
        print('profile constants and x1, l1 fixed to', num)
        main(4, num)
    else:
        print('all constants symbolic, levels <= 4')
        main(3)
