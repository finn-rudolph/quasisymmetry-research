"""M23: third-order conditions reduced modulo Q2 (vacuum).

Jet variables: k0, k1 (kappa, kappa'; kappa'' by the Riccati/Pinney equation), P0..P6, T0, T1 (T'' eliminated with
Q2 = 0, which is linear in T'' with coefficient (8/3) T), Ti = 1/T0.
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from engine import Engine
from engine2 import Engine2

PMAX = 6


class Engine3(Engine2):
    def __init__(self, pmax=PMAX, Q2src=None):
        # first pass: Q2 in the unreduced ring
        E2 = Engine2()
        E2.setB(); E2.first_order()
        c2, Q2 = E2.level(2)
        self.E2 = E2
        self.kmax = self.tmax = pmax
        names = ['L', 'nui', 'Ti', 'u', 'v', 'k0', 'k1']
        names += ['P%d' % i for i in range(pmax + 1)]
        names += ['T0', 'T1', 'nu']
        self.cnames = list(E2.cnames)
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.relL = g['L'] * g['k0'] - 1
        self.relnu = g['nui'] * g['nu'] - 1
        self.relT = g['Ti'] * g['T0'] - 1
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        L, k0, k1, nu, nui = g['L'], g['k0'], g['k1'], g['nu'], g['nui']
        P0, P1, T0 = g['P0'], g['P1'], g['T0']
        # translate Q2 into this ring: Q2 = (8/3) T0 T2 + rest
        iT2 = E2.idx['T2']
        rest = {}
        lead = {}
        for m, c in Q2.to_dict().items():
            if m[iT2] == 0:
                rest[m] = c
            else:
                assert m[iT2] == 1
                lead[m] = c
        def tr(d):
            out = {}
            for m, c in d.items():
                mm = [0] * len(names)
                for i, e in enumerate(m):
                    if e:
                        nm = E2.names[i]
                        if nm == 'T2':
                            continue
                        mm[self.idx[nm]] = e
                out[tuple(mm)] = out.get(tuple(mm), fmpq(0)) + c
            return self.ctx.from_dict(out)
        lead_p = tr(lead)
        assert lead_p == fmpq(8, 3) * T0, lead_p
        rest_p = tr(rest)
        self.Q2rest = rest_p
        self.T2expr = self.red(-fmpq(3, 8) * rest_p * g['Ti'])
        self.dtab = {'k0': k1,
                     'k1': self.red(2 * P0 * k1 - (P0 * P0 - P1 + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * T0 * L),
                     'L': self.red(-L * L * k1),
                     'T0': g['T1'], 'T1': self.T2expr, 'Ti': self.red(-g['Ti'] * g['Ti'] * g['T1'])}
        for i in range(pmax):
            self.dtab['P%d' % i] = g['P%d' % (i + 1)]
        self.a = L
        self.d = k0
        self.sig = self.red((L * k1 - P0) * nui)
        self.b = self.red(self.d * self.sig)
        self.kap = k0
        self.tau = self.red(T0 - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}
        self.hi = [self.idx['P%d' % pmax]]

    def red(self, p):
        p = divmod(p, self.relL)[1]
        p = divmod(p, self.relnu)[1]
        return divmod(p, self.relT)[1]

    def dphi(self, p):
        out = self.zero
        dg = p.degrees()
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if dg[i] > 0:
                out = out + p.derivative(i) * dv
        if dg[self.hi[0]] > 0:
            raise RuntimeError('jet order exhausted')
        return self.red(out)

    def porder(self, p):
        dg = p.degrees()
        return max([i for i in range(self.kmax + 1) if dg[self.idx['P%d' % i]] > 0], default=-1)


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = Engine3()
    E.setB(); E.first_order()
    c2, Q2 = E.level(2)
    print('Q2 reduced (must be 0):', Q2)
    print('time %.1fs' % (time.time() - t0))
    c3, Q3 = E.level(3)
    for name, p in (('A3', c3[0]), ('B3', c3[1]), ('C3', c3[2]), ('Q3', Q3)):
        po = E.porder(p)
        dg = p.degrees()
        print(name, 'P-order', po, 'terms', len(p), 'deg in top P:', dg[E.idx['P%d' % po]], 'Ti-degree', dg[E.idx['Ti']])
        sep = p.derivative(E.idx['P%d' % po])
        print('  separant terms:', len(sep), sep if len(sep) < 30 else '')
    print('time %.1fs' % (time.time() - t0))
