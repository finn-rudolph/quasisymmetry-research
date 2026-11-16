"""M23: the recurrence in quadrupole variables.

Unknown functions: kappa (jets k0, k1; kappa'' eliminated), P = kappa'/kappa - nu sigma, T = tau + nu/kappa^2
(jets P0.., T0..).  In vacuum the transverse Hessian of the scalar potential on the axis is, in the Frenet frame (n, b),
G = [[-P, -T], [-T, P]]  (D1 perp = G x1), and

    sigma = (kappa'/kappa - P)/nu,   tau = T - nu/kappa^2,
    kappa'' = 2 P kappa' - (P^2 - P' + nu^2) kappa + nu^2/kappa^3 - 2 nu T/kappa      (Riccati, g = eta = 1, I2 = 0).
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from engine import Engine

PMAX = 7


class Engine2(Engine):
    def __init__(self, pmax=PMAX):
        self.kmax = self.tmax = pmax
        names = ['L', 'nui', 'u', 'v', 'k0', 'k1']
        names += ['P%d' % i for i in range(pmax + 1)]
        names += ['T%d' % i for i in range(pmax + 1)]
        names += ['nu']
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03',
                       'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4']
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.relL = g['L'] * g['k0'] - 1
        self.relnu = g['nui'] * g['nu'] - 1
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        L, k0, k1, nu, nui = g['L'], g['k0'], g['k1'], g['nu'], g['nui']
        P0, P1, T0 = g['P0'], g['P1'], g['T0']
        self.dtab = {'k0': k1,
                     'k1': self.red(2 * P0 * k1 - (P0 * P0 - P1 + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * T0 * L),
                     'L': self.red(-L * L * k1)}
        for i in range(pmax):
            self.dtab['P%d' % i] = g['P%d' % (i + 1)]
            self.dtab['T%d' % i] = g['T%d' % (i + 1)]
        self.a = L
        self.d = k0
        self.sig = self.red((L * k1 - P0) * nui)
        self.b = self.red(self.d * self.sig)
        self.kap = k0
        self.tau = self.red(T0 - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}
        self.hi = [self.idx['P%d' % pmax], self.idx['T%d' % pmax]]

    def dphi(self, p):
        out = self.zero
        dg = p.degrees()
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if dg[i] > 0:
                out = out + p.derivative(i) * dv
        if dg[self.hi[0]] > 0 or dg[self.hi[1]] > 0:
            raise RuntimeError('jet order exhausted')
        return self.red(out)

    def level(self, n, verbose=False):
        Vs = self.reconstruct(n)
        self.V[n] = Vs
        self._Dcache.pop(n, None)
        R = self.terminal(n + 1)
        c = [self.coeff_uv(R, n - 1 - k, k) for k in range(n)]
        f = self.red(c[1] * self.nui * self.a) * fmpq(n + 1, n * (n - 1))
        self.f[n] = f
        Vn = list(Vs)
        Vn[1] = Vn[1] + f * self.u ** n
        self.V[n] = Vn
        self._Dcache.pop(n, None)
        h = -2 * self.g['P0']          # 2 (a'/a + nu sigma) = -2 P
        ode = self.red((n - 1) * self.nu * c[0] + self.dphi(c[1]) + h * c[1])
        self.cond[n] = (c, ode)
        return c, ode

    def orders(self, p):
        dg = p.degrees()
        po = max([i for i in range(self.kmax + 1) if dg[self.idx['P%d' % i]] > 0], default=-1)
        to = max([i for i in range(self.kmax + 1) if dg[self.idx['T%d' % i]] > 0], default=-1)
        return po, to


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = Engine2()
    E.setB(); E.first_order()
    c2, Q2 = E.level(2)
    print('Q2: orders (P,T)', E.orders(Q2), 'terms', len(Q2))
    print('Q2 =', Q2)
    print('B2 = c1:', c2[1])
    print('A2 = c0:', c2[0])
    c3, Q3 = E.level(3)
    for name, p in (('A3', c3[0]), ('B3', c3[1]), ('C3', c3[2]), ('Q3', Q3)):
        po, to = E.orders(p)
        print(name, 'orders (P,T)', (po, to), 'terms', len(p))
        print('  d/dP%d:' % po, p.derivative(E.idx['P%d' % po]), ' d/dT%d:' % to, p.derivative(E.idx['T%d' % to]))
    print('time %.1fs' % (time.time() - t0))
