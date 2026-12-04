"""M141: X28's pressure recurrence (M23's EngineP) specialised to a helical axis: kappa = k0, T = T0 constant (so the
torsion tau = T0 + I2 - nu/k0^2 is constant), P = x with x' = x^2 + C, C = nu^2 - nu^2/k0^4 + 2 T0 nu/k0^2
((K) on a constant-curvature axis). Stellarator-symmetric constants: b11 = c21 = c03 = e31 = e13 = 0.
Everything is a polynomial in x, u, v over the constants. As EngineG0 (M23, the G = 0 class), with the level-5
sources beta3, bS[3], IS[5] of engine_g0.py.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'M23'))
from flint import fmpq_mpoly_ctx, Ordering, fmpq  # noqa: E402
from engine_p import EngineP  # noqa: E402


class EngineHel(EngineP):
    def __init__(self, zero=('b11', 'c21', 'c03', 'e31', 'e13')):
        names = ['x', 'L', 'nui', 'u', 'v', 'k0', 'nu', 'T0']
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03',
                       'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4', 'I2', 'pp', 'I4', 'pp2']
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        for z in zero:
            g[z] = self.zero
        L, k0, nu, nui, x, T0 = g['L'], g['k0'], g['nu'], g['nui'], g['x'], g['T0']
        self.relL = L * k0 - 1
        self.relnu = nui * nu - 1
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        self.C = nu * nu - nu * nu * L ** 4 + 2 * T0 * nu * L * L
        self.dtab = {'x': self.red(x * x + self.C)}
        self.a = L
        self.d = k0
        self.sig = self.red(-x * nui)              # P = kappa'/kappa - nu sigma with kappa' = 0
        self.b = self.red(self.d * self.sig)
        self.kap = k0
        self.tau = self.red(T0 + g['I2'] - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def red(self, p):
        p = divmod(p, self.relL)[1]
        return divmod(p, self.relnu)[1]

    def dphi(self, p):
        i = self.idx['x']
        if p.degrees()[i] == 0:
            return self.zero
        return self.red(p.derivative(i) * self.dtab['x'])

    def Tinv3(self, t):
        c = lambda i, j: self.coeff_uv(t, i, j)
        t30, t21, t12, t03 = c(3, 0), c(2, 1), c(1, 2), c(0, 3)
        u, v = self.u, self.v
        x21 = t30
        x12 = -t03
        x30 = (2 * x12 - t21) / 3
        x03 = (t12 + 2 * x21) / 3
        return x30 * u ** 3 + x21 * u * u * v + x12 * u * v * v + x03 * v ** 3

    def setB(self, B=None):
        EngineP.setB(self, B)
        g = self.g
        S, q = self.S, self.q
        beta1 = self.beta[1]
        rhs3 = g['pp'] * S[3] + g['pp2'] * q * S[1] - g['j2'] * q * self.T(beta1)
        beta3 = self.red(self.nui * self.Tinv3(self.red(rhs3)))
        assert self.red(self.nu * self.T(beta3) - rhs3) == 0
        self.beta[3] = beta3
        self.bS[3] = self.red(beta3 + self.beta[2] * S[1] + beta1 * S[2])
        self.IS[5] = self.red(g['I2'] * q * S[3] + g['I4'] * q * q * S[1])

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
        h = self.red(-2 * self.g['x'])            # 2 (a'/a + nu sigma) = -2 P
        ode = self.red((n - 1) * self.nu * c[0] + self.dphi(c[1]) + h * c[1])
        self.cond[n] = (c, ode)
        return c, ode


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = EngineHel()
    E.setB()
    E.first_order()
    print('R2 = 0:', E.terminal(2).is_zero())
    for n in (2, 3, 4):
        c, ode = E.level(n)
        print('level(%d): c sizes %s, ode %d terms, x-degrees %s; %.1fs' % (
            n, [len(t) for t in c], len(ode), [t.degrees()[E.idx['x']] for t in c] + [ode.degrees()[E.idx['x']]],
            time.time() - t0), flush=True)
