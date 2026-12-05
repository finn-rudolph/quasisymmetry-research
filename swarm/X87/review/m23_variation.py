"""Referee check of X87's level-6 matrix with M23's engine lineage (independent of X85-referee/X87 code).

M23's EngineP (general P, T jets with Riccati built in) is extended to level 6 with exactly the source terms that
M23's EngineG0/EngineG05 add on the G0 class (beta3, beta4, bS3, bS4, IS5, IS6, B5), but on the general jet ring.
Lower profile constants are fixed to rationals (seeded), upper constants g50..g05, j4, I6 stay symbolic, nu stays
symbolic.  The part of C52, C53, C54, Q5 linear in the upper constants is compared with X87's level6.md formulas
R1..R4 rewritten in M23's variables x = -sigma = (P0 - L k1)/nu, h = L^2, x1 = Dx/nu, h1 = Dh/nu.

Usage: swarm/sw run X87 swarm/X87/review/m23_variation.py <seed>   (seed 0: all lower constants zero)
"""
import random
import sys
import time

sys.path.insert(0, "swarm/M23")
from flint import fmpq, fmpq_mpoly_ctx, Ordering  # noqa: E402
from engine import Engine  # noqa: E402
from engine_p import EngineP  # noqa: E402
from engine_g0 import EngineG0  # noqa: E402
from engine_g0_5 import EngineG05  # noqa: E402

LOWER = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'I2', 'pp',
         'I4', 'pp2']
UPPER = ['g50', 'g41', 'g32', 'g23', 'g14', 'g05', 'j4', 'I6']


class EngineP6(EngineP):
    def __init__(self, low, pmax=9):
        # EngineP.__init__ with the level-6 constants added; lower constants replaced by rationals.
        self.kmax = self.tmax = pmax
        names = ['L', 'nui', 'u', 'v', 'k0', 'k1']
        names += ['P%d' % i for i in range(pmax + 1)]
        names += ['T%d' % i for i in range(pmax + 1)]
        names += ['nu']
        self.cnames = LOWER + UPPER
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        for k, val in low.items():
            g[k] = self.ctx.constant(fmpq(val))
        self.idx = {n: i for i, n in enumerate(names)}
        self.relL = g['L'] * g['k0'] - 1
        self.relnu = g['nui'] * g['nu'] - 1
        self.one = self.ctx.constant(1)
        self.zero = self.ctx.constant(0)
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
        self.tau = self.red(T0 + g['I2'] - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}
        self.hi = [self.idx['P%d' % pmax], self.idx['T%d' % pmax]]

    def setB(self, B=None):
        g, u, v = self.g, self.u, self.v
        B = {1: u,
             2: g['b20'] * u * u + g['b11'] * u * v + g['b02'] * v * v,
             3: g['c30'] * u ** 3 + g['c21'] * u * u * v + g['c12'] * u * v * v + g['c03'] * v ** 3,
             4: g['e40'] * u ** 4 + g['e31'] * u ** 3 * v + g['e22'] * u * u * v * v + g['e13'] * u * v ** 3
                + g['e04'] * v ** 4,
             5: g['g50'] * u ** 5 + g['g41'] * u ** 4 * v + g['g32'] * u ** 3 * v * v + g['g23'] * u * u * v ** 3
                + g['g14'] * u * v ** 4 + g['g05'] * v ** 5}
        EngineP.setB(self, B)
        S, q = self.S, self.q
        # EngineG0.setB body (beta3, bS3, IS5)
        beta1, beta2 = self.beta[1], self.beta[2]
        rhs3 = g['pp'] * S[3] + g['pp2'] * q * S[1] - g['j2'] * q * self.T(beta1)
        beta3 = self.red(self.nui * EngineG0.Tinv3(self, self.red(rhs3)))
        assert self.red(self.nu * self.T(beta3) - rhs3) == 0
        self.beta[3] = beta3
        self.bS[3] = self.red(beta3 + beta2 * S[1] + beta1 * S[2])
        self.IS[5] = self.red(g['I2'] * q * S[3] + g['I4'] * q * q * S[1])
        # EngineG05.setB body (beta4, bS4, IS6)
        b1, b2, b3 = self.beta[1], self.beta[2], self.beta[3]
        rhs = self.red(g['pp'] * S[4] + g['pp2'] * q * S[2] - g['j2'] * q * self.T(b2))
        c = lambda i, j: self.coeff_uv(rhs, i, j)
        mean = (3 * c(4, 0) + c(2, 2) + 3 * c(0, 4)) / 8
        rhs0 = self.red(rhs - mean * q * q)
        b4 = self.red(self.nui * EngineG05.Tinv4(self, rhs0))
        assert self.red(self.nu * self.T(b4) - rhs0) == 0
        self.beta[4] = b4
        self.bS[4] = self.red(b4 + b3 * S[1] + b2 * S[2] + b1 * S[3])
        self.IS[6] = self.red(g['I2'] * q * S[4] + g['I4'] * q * q * S[2] + g['I6'] * q ** 3)


def upper_part(E, p):
    iu = [E.idx[n] for n in UPPER]
    lin, bad = {}, 0
    for m, c in p.to_dict().items():
        dgu = sum(m[i] for i in iu)
        if dgu == 1:
            lin[m] = c
        elif dgu > 1:
            bad += 1
    assert bad == 0, 'not affine in the upper constants'
    return E.ctx.from_dict(lin) if lin else E.zero


def predicted(E):
    """X87 level6.md R1..R4 turned into delta C52, C53, C54, Q5 in M23's variables."""
    g = E.g
    nu, nui, L, k0, k1 = g['nu'], g['nui'], g['L'], g['k0'], g['k1']
    x = E.red((g['P0'] - L * k1) * nui)
    h = E.red(L * L)
    x1 = E.red(E.dphi(x) * nui)
    h1 = E.red(E.dphi(h) * nui)
    y = E.red(x * x + h * h)
    yd = E.red(2 * x * x1 + 2 * h * h1)
    Lf = E.red(4 * x * x - y - 2 * x1)
    Bf = E.red(x * y - yd / 2)
    G = {n: g[n] for n in UPPER}
    j = E.red(G['j4'] * nui)
    i = E.red(G['I6'] * nui)
    a = 10 * G['g50'] - 2 * G['g32'] + j
    b = 2 * G['g41'] - G['g23']
    c = 2 * G['g32'] - 2 * G['g14'] + j
    d = G['g23'] - 2 * G['g05']
    e = 6 * G['g14'] + 5 * j
    f = 30 * G['g50'] - 5 * j
    R1 = E.red(a + 3 * x * b + y * c - 2 * h * i)
    R2 = E.red(3 * b + 4 * x * c + 5 * y * d)
    R3 = E.red(c + 5 * x * d + y * e - 6 * h * i)
    R4 = E.red(Lf * a + 3 * Bf * b + f + 6 * h * i)
    hinv = k0 * k0
    return {'C52': E.red(nu * hinv * R1), 'C53': E.red(nu * hinv * R2 / 3), 'C54': E.red(nu * hinv * R3 / 6),
            'Q5': E.red(-2 * nu * nu * hinv * R4 / 3)}


def main(seed):
    t0 = time.time()
    rnd = random.Random(seed)
    low = {n: (fmpq(rnd.randint(-9, 9), rnd.randint(1, 7)) if seed else fmpq(0)) for n in LOWER}
    print('seed', seed, 'lower constants', {k: str(v) for k, v in low.items()}, flush=True)
    E = EngineP6(low)
    E.setB()
    E.first_order()
    for n in (2, 3, 4, 5):
        c, ode = E.level(n)
        print('level', n + 1, 'sizes', [len(x) for x in c], len(ode), '%.0fs' % (time.time() - t0), flush=True)
    rows = {'C52': c[2], 'C53': c[3], 'C54': c[4], 'Q5': ode}
    pred = predicted(E)
    ok = True
    for name, p in rows.items():
        dp = upper_part(E, p)
        pr = pred[name]
        same = E.red(dp - pr) == 0
        opp = E.red(dp + pr) == 0
        print(name, 'delta terms', len(dp), 'equal to X87:', same, ' equal to minus X87:', opp, flush=True)
        ok &= same
    print('M23_LINEAGE_MATRIX_MATCH' if ok else 'MISMATCH', '%.0fs' % (time.time() - t0))


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
