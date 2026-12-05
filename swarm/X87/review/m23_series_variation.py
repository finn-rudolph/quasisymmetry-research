"""Referee check of X87's level-6 matrix with M23's engine lineage, on exact random Taylor germs.

The general-jet M23 engine at level 6 does not fit 4 GB (m23_variation.py, killed).  Here the axis is an exact
Taylor polynomial germ: P(s), T(s) random rational polynomials, kappa(s) the Taylor solution of M23's own (K)
equation (engine_p.py dtab['k1']), 1/kappa its Taylor inverse, all truncated at s-degree N.  M23's recurrence
(Engine.reconstruct/terminal/level of engine.py and engine_p.py, unchanged) runs on these series with the level-6
sources of engine_g0.py / engine_g0_5.py (beta3, beta4, bS3, bS4, IS5, IS6, B5).  Each derivative costs one order of
accuracy; the run is repeated with a larger N and the low coefficients must agree.  Lower constants: random rationals
(seeded); upper constants g50..g05, j4, I6 symbolic.  The part of C52, C53, C54, Q5 linear in the upper constants is
compared, coefficient by coefficient in s up to s^M, with X87 level6.md R1..R4 evaluated on the same germ.

Usage: swarm/sw run X87 swarm/X87/review/m23_series_variation.py <seed> <N> <M>
"""
import random
import sys
import time

sys.path.insert(0, "swarm/M23")
from flint import fmpq, fmpq_mpoly_ctx, Ordering  # noqa: E402
from engine_p import EngineP  # noqa: E402
from engine_g0 import EngineG0  # noqa: E402
from engine_g0_5 import EngineG05  # noqa: E402

LOWER = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'I2', 'pp',
         'I4', 'pp2']
UPPER = ['g50', 'g41', 'g32', 'g23', 'g14', 'g05', 'j4', 'I6']


def rnd_q(r, lo=-9, hi=9, den=7):
    n = 0
    while n == 0:
        n = r.randint(lo, hi)
    return fmpq(n, r.randint(1, den))


class SeriesEngine(EngineP):
    def __init__(self, seed, N):
        r = random.Random(seed)
        self.N = N
        names = ['u', 'v', 's'] + UPPER
        self.names = names
        self.cnames = UPPER
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        self.idx = {n: i for i, n in enumerate(names)}
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        self.eta = fmpq(1)
        self.u, self.v = self.g['u'], self.g['v']
        self.q = self.u * self.u + self.v * self.v
        g = self.g
        nu = rnd_q(r)
        self.nu_val = nu
        low = {n: rnd_q(r) for n in LOWER}
        self.low = low
        for k, val in low.items():
            g[k] = self.ctx.constant(val)
        g['nu'] = self.ctx.constant(nu)
        g['nui'] = self.ctx.constant(1 / nu)
        s = g['s']
        kc = [rnd_q(r, 1, 9, 5), rnd_q(r)]
        pc = [rnd_q(r) for _ in range(80)]
        tc = [rnd_q(r) for _ in range(80)]
        assert N < 80
        P = sum((pc[i] * s ** i for i in range(N + 1)), self.zero)
        T = sum((tc[i] * s ** i for i in range(N + 1)), self.zero)
        # Taylor solution of M23's (K): k'' = 2 P k' - (P^2 - P' + nu^2) k + nu^2 k^-3 - 2 nu T k^-1
        for m in range(N - 1):
            k = sum((c * s ** i for i, c in enumerate(kc)), self.zero)
            L = self.inv(k)
            rhs = self.red(2 * P * self.ds(k) - (P * P - self.ds(P) + nu * nu) * k + nu * nu * L ** 3 - 2 * nu * T * L)
            cm = self.cs(rhs, m)
            kc.append(cm / ((m + 1) * (m + 2)))
        k = sum((c * s ** i for i, c in enumerate(kc)), self.zero)
        L = self.inv(k)
        self.Pser, self.Tser, self.kser, self.Lser = P, T, k, L
        g['P0'], g['L'], g['k0'] = P, L, k
        self.a = L
        self.d = k
        self.sig = self.red((L * self.ds(k) - P) / nu)
        self.b = self.red(self.d * self.sig)
        self.kap = k
        self.tau = self.red(T + low['I2'] - nu * L * L)
        self.nu, self.nui = g['nu'], g['nui']
        self.iota = {0: g['nu'], 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}
        # Riccati as a check of the germ: sigma' + nu (1 + sigma^2 + L^4) + 2 (tau - I2) L^2 = O(s^(N-1))
        ric = self.red(self.ds(self.sig) + nu * (1 + self.sig ** 2 + L ** 4) + 2 * (self.tau - low['I2']) * L * L)
        assert all(self.cs(ric, i) == 0 for i in range(N - 2)), 'Riccati'

    def cs(self, p, i):
        """coefficient of s^i of a polynomial in s only (constant in the rest)."""
        out = self.zero
        for m, c in p.to_dict().items():
            if m[self.idx['s']] == i:
                mm = list(m); mm[self.idx['s']] = 0
                out += self.ctx.from_dict({tuple(mm): c})
        if out.is_constant():
            return fmpq(out.constant_coefficient()) if hasattr(out, 'constant_coefficient') else out
        return out

    def coef_s(self, p, i):
        """coefficient of s^i as a polynomial in the other generators."""
        d = {}
        for m, c in p.to_dict().items():
            if m[self.idx['s']] == i:
                mm = list(m); mm[self.idx['s']] = 0
                d[tuple(mm)] = c
        return self.ctx.from_dict(d) if d else self.zero

    def inv(self, k):
        k0 = k.to_dict().get(tuple([0] * len(self.names)))
        assert k0
        e = self.red(1 - k / k0)          # k = k0 (1 - e)
        out, pw = self.one, self.one
        for _ in range(self.N):
            pw = self.red(pw * e)
            out = out + pw
        return self.red(out / k0)

    def ds(self, p):
        return p.derivative(self.idx['s'])

    def red(self, p):
        i = self.idx['s']
        d = {m: c for m, c in p.to_dict().items() if m[i] <= self.N}
        return self.ctx.from_dict(d) if d else self.zero

    def dphi(self, p):
        return self.red(p.derivative(self.idx['s']))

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
        beta1, beta2 = self.beta[1], self.beta[2]
        rhs3 = g['pp'] * S[3] + g['pp2'] * q * S[1] - g['j2'] * q * self.T(beta1)
        beta3 = self.red(self.nui * EngineG0.Tinv3(self, self.red(rhs3)))
        assert self.red(self.nu * self.T(beta3) - rhs3) == 0
        self.beta[3] = beta3
        self.bS[3] = self.red(beta3 + beta2 * S[1] + beta1 * S[2])
        self.IS[5] = self.red(g['I2'] * q * S[3] + g['I4'] * q * q * S[1])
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
    lin = {}
    for m, c in p.to_dict().items():
        dgu = sum(m[i] for i in iu)
        assert dgu <= 1, 'not affine in the upper constants'
        if dgu == 1:
            lin[m] = c
    return E.ctx.from_dict(lin) if lin else E.zero


def predicted(E):
    g = E.g
    nu = E.nu_val
    x = E.red(-E.sig)
    h = E.red(E.Lser * E.Lser)
    x1 = E.red(E.dphi(x) / nu)
    h1 = E.red(E.dphi(h) / nu)
    y = E.red(x * x + h * h)
    yd = E.red(2 * x * x1 + 2 * h * h1)
    Lf = E.red(4 * x * x - y - 2 * x1)
    Bf = E.red(x * y - yd / 2)
    G = {n: g[n] for n in UPPER}
    j = G['j4'] / nu
    i = G['I6'] / nu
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
    hinv = E.red(E.kser * E.kser)
    return {'C52': E.red(nu * hinv * R1), 'C53': E.red(nu * hinv * R2 / 3), 'C54': E.red(nu * hinv * R3 / 6),
            'Q5': E.red(-2 * nu * nu * hinv * R4 / 3)}


def run(seed, N):
    t0 = time.time()
    E = SeriesEngine(seed, N)
    E.setB()
    E.first_order()
    for n in (2, 3, 4, 5):
        c, ode = E.level(n)
        print('  N=%d level %d sizes' % (N, n + 1), [len(x) for x in c], len(ode), '%.0fs' % (time.time() - t0),
              flush=True)
    rows = {'C52': c[2], 'C53': c[3], 'C54': c[4], 'Q5': ode}
    return E, rows


def main(seed, N, M):
    print('seed', seed, flush=True)
    E, rows = run(seed, N)
    E2, rows2 = run(seed, N + 8)
    print('nu =', E.nu_val, ' kappa(0) =', E.kser.to_dict().get((0,) * len(E.names)),
          ' lower =', {k: str(v) for k, v in E.low.items()})
    pred = predicted(E)
    ok = True
    for name in rows:
        d1, d2 = upper_part(E, rows[name]), upper_part(E2, rows2[name])
        for i in range(M + 1):
            a1, a2 = E.coef_s(d1, i), E.coef_s(d2, i)
            assert str(a1) == str(a2), ('truncation not converged', name, i)
            same = E.red(a1 - E.coef_s(pred[name], i)) == 0
            ok &= same
            if i == 0:
                print(name, 's^0 delta part:', a1)
        # offsets converge too (sanity of truncation for the full row)
        full_same = all(str(E.coef_s(rows[name], i)) == str(E2.coef_s(rows2[name], i)) for i in range(M + 1))
        print(name, 'delta part equals X87 prediction for s^0..s^%d:' % M,
              all(E.red(E.coef_s(d1, i) - E.coef_s(pred[name], i)) == 0 for i in range(M + 1)),
              '; full row converged in N:', full_same, flush=True)
    print('M23_SERIES_MATRIX_MATCH' if ok else 'MISMATCH')


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
