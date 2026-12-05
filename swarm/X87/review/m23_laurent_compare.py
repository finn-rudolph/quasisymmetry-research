"""Referee check: full level-2..6 rows (offsets included, all 25 profile constants symbolic) from M23's engine
lineage versus X87's direct exporter, on X87's Laurent chart k = t, t' = t, nu = 1, sigma = 0 (Riccati fixes tau).

This is a varying-curvature chart that is not one of the classes X87 validated on.  M23 side: engine.py / engine_p.py
recurrence unchanged, with the level-6 sources of engine_g0.py / engine_g0_5.py.  X87 side: boozer.py through
export_rows.laurent().  Rows are compared exactly after renaming generators.

Usage: swarm/sw run X87 swarm/X87/review/m23_laurent_compare.py
"""
import sys
import time

sys.path.insert(0, "swarm/M23")
sys.path.insert(0, "swarm/X87")
from flint import fmpq, fmpq_mpoly_ctx, Ordering  # noqa: E402
from engine_p import EngineP  # noqa: E402
from engine_g0 import EngineG0  # noqa: E402
from engine_g0_5 import EngineG05  # noqa: E402

LOWER = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'I2', 'pp',
         'I4', 'pp2']
UPPER = ['g50', 'g41', 'g32', 'g23', 'g14', 'g05', 'j4', 'I6']


NU = fmpq(1)
SIG = None      # sigma as a function of (t, L); None: sigma = 0
TDOT = None     # t' as a function of (t, L); None: t' = t


class LaurentEngine(EngineP):
    def __init__(self):
        names = ['L', 'u', 'v', 't'] + LOWER + UPPER
        self.names = names
        self.cnames = LOWER + UPPER
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        self.relL = g['L'] * g['t'] - 1
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        t, L = g['t'], g['L']
        nu = self.ctx.constant(NU)
        g['nu'] = nu
        g['nui'] = self.ctx.constant(1 / NU)
        td = t if TDOT is None else self.red(TDOT(t, L))
        self.dtab = {'t': td, 'L': self.red(-L * L * td)}
        sig = self.zero if SIG is None else self.red(SIG(t, L))
        g['P0'] = self.red(td * L - nu * sig)     # P = k'/k - nu sigma
        g['k0'] = t
        self.a, self.d, self.kap = L, t, t
        self.sig = sig
        self.b = self.red(t * sig)
        # Riccati: sigma' + nu (1 + sigma^2 + L^4) + 2 (tau - I2) L^2 = 0
        self.tau = self.red(g['I2'] - (self.dphi(sig) + nu * (1 + sig * sig + L ** 4)) * t * t / 2)
        self.nu, self.nui = nu, g['nui']
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def red(self, p):
        return divmod(p, self.relL)[1]

    def dphi(self, p):
        out = self.zero
        dg = p.degrees()
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if dg[i] > 0:
                out = out + p.derivative(i) * dv
        return self.red(out)

    setB_sources = None


def setB(self):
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


LaurentEngine.setB = setB


def canon(p, names, drop=()):
    out = {}
    for m, c in p.to_dict().items():
        key = tuple(sorted((names[i], int(e)) for i, e in enumerate(m) if e and names[i] not in drop))
        out[key] = out.get(key, 0) + c
    return {k: v for k, v in out.items() if v != 0}


def main():
    t0 = time.time()
    E = LaurentEngine()
    E.setB()
    E.first_order()
    m23 = {}
    for n in (2, 3, 4, 5):
        c, ode = E.level(n)
        for j in range(2, n):
            m23['C%d%d' % (n, j)] = c[j]
        m23['Q%d' % n] = ode
    print('M23 lineage done %.0fs' % (time.time() - t0), flush=True)
    from boozer import AxisRing, Geometry, Sources
    if SIG is None and TDOT is None and NU == 1:
        from export_rows import laurent
        r = laurent()
    else:
        r = AxisRing(["L", "t"])
        L, t = r.g["L"], r.g["t"]
        r.rules = [L * t - 1]
        td = r.red(TDOT(t, L))
        r.derivatives.update(t=td, L=r.red(-L * L * td))
        r.k, r.ki = t, L
        r.nu, r.ni = r.ctx.constant(NU), r.ctx.constant(1 / NU)
        r.sigma = r.red(SIG(t, L))
        r.tau = r.red(r.g["I2"] - (r.D(r.sigma) + r.nu * (1 + r.sigma ** 2 + L ** 4)) * t * t / 2)
    field = Geometry(r, Sources(r))
    field.first()
    x87 = {}
    for m in (2, 3, 4, 5):
        x87.update(field.level(m))
    print('X87 exporter done %.0fs' % (time.time() - t0), flush=True)
    assert set(x87) == set(m23), (sorted(x87), sorted(m23))
    ok = True
    for name in sorted(x87):
        a = canon(m23[name], E.names)
        b = canon(x87[name], r.names)
        same = a == b
        neg = a == {k: -v for k, v in b.items()}
        ok &= same
        print(name, 'terms', len(a), len(b), 'identical:', same, ' opposite:', neg, flush=True)
    print('LAURENT_FULL_ROWS_IDENTICAL' if ok else 'LAURENT_MISMATCH', '%.0fs' % (time.time() - t0))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'skew':
        # k = t, t' = t + 2, sigma = t + 3/t, nu = 3/2: P and sigma nonconstant, nu != 1
        NU = fmpq(3, 2)
        SIG = lambda t, L: t + 3 * L
        TDOT = lambda t, L: t + 2
        print('chart: k = t, t\' = t + 2, sigma = t + 3/t, nu = 3/2')
    else:
        print('chart: X87 laurent, k = t, t\' = t, sigma = 0, nu = 1')
    main()
