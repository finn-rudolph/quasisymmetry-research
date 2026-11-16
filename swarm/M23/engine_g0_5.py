"""M23: class G = 0 with pressure/current, extended to level 5 (needs b5, beta4, S5, [IS]_6, iota_4 = j4, I6)."""
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from engine import Engine
from engine_p import EngineP
from engine_g0 import EngineG0


class EngineG05(EngineG0):
    def __init__(self):
        names = ['k1', 'L', 'nui', 'u', 'v', 'k0', 'nu', 'A']
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03',
                       'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4', 'I2', 'pp', 'I4', 'pp2',
                       'g50', 'g41', 'g32', 'g23', 'g14', 'g05', 'I6']
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        L, k0, k1, nu, nui = g['L'], g['k0'], g['k1'], g['nu'], g['nui']
        self.relL = L * k0 - 1
        self.relnu = nui * nu - 1
        self.relE = k1 * k1 + nu * nu * k0 * k0 + nu * nu * L * L - 2 * nu * nu * g['A']
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        self.dtab = {'k0': k1, 'k1': self.red(-nu * nu * k0 + nu * nu * L ** 3), 'L': self.red(-L * L * k1)}
        self.a = L
        self.d = k0
        self.sig = self.red(L * k1 * nui)
        self.b = self.red(self.d * self.sig)
        self.kap = k0
        self.tau = self.red(g['I2'] - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def Bforms(self):
        g = self.g
        u, v = self.u, self.v
        return {1: u,
                2: g['b20'] * u * u + g['b11'] * u * v + g['b02'] * v * v,
                3: g['c30'] * u ** 3 + g['c21'] * u * u * v + g['c12'] * u * v * v + g['c03'] * v ** 3,
                4: g['e40'] * u ** 4 + g['e31'] * u ** 3 * v + g['e22'] * u * u * v * v + g['e13'] * u * v ** 3
                   + g['e04'] * v ** 4,
                5: g['g50'] * u ** 5 + g['g41'] * u ** 4 * v + g['g32'] * u ** 3 * v * v + g['g23'] * u * u * v ** 3
                   + g['g14'] * u * v ** 4 + g['g05'] * v ** 5}

    def Tinv4(self, t):
        """zero-mean inverse of T_theta on zero-mean quartic forms."""
        c = lambda i, j: self.coeff_uv(t, i, j)
        t40, t31, t22, t13, t04 = c(4, 0), c(3, 1), c(2, 2), c(1, 3), c(0, 4)
        assert self.red(3 * t40 + t22 + 3 * t04) == 0, 'quartic not of zero mean'
        u, v = self.u, self.v
        x31 = t40; x13 = -t04
        x22 = 3 * (t31 - t13) / 16
        x40 = (2 * x22 - t31) / 4; x04 = (t13 + 2 * x22) / 4
        return x40 * u ** 4 + x31 * u ** 3 * v + x22 * u * u * v * v + x13 * u * v ** 3 + x04 * v ** 4

    def setB(self, B=None):
        EngineG0.setB(self, B if B is not None else self.Bforms())
        g = self.g
        S, q = self.S, self.q
        b1, b2, b3 = self.beta[1], self.beta[2], self.beta[3]
        rhs = self.red(g['pp'] * S[4] + g['pp2'] * q * S[2] - g['j2'] * q * self.T(b2))
        c = lambda i, j: self.coeff_uv(rhs, i, j)
        mean = (3 * c(4, 0) + c(2, 2) + 3 * c(0, 4)) / 8
        rhs0 = self.red(rhs - mean * q * q)
        b4 = self.red(self.nui * self.Tinv4(rhs0))
        assert self.red(self.nu * self.T(b4) - rhs0) == 0
        self.beta[4] = b4
        self.bS[4] = self.red(b4 + b3 * S[1] + b2 * S[2] + b1 * S[3])
        self.IS[6] = self.red(g['I2'] * q * S[4] + g['I4'] * q * q * S[2] + g['I6'] * q ** 3)


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = EngineG05()
    E.setB(); E.first_order()
    for n in (2, 3, 4, 5):
        c, Qn = E.level(n)
        print('level', n, 'terms:', [len(x) for x in c], len(Qn), ' t=%.0fs' % (time.time() - t0), flush=True)
