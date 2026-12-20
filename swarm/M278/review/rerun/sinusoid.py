"""M278. The open case of hypothesis (K): X151 J's "quadratic in a sinusoid" geometry (spin.md (J4), ratio r = -1,
divergent spin) with FREE shear and cubic transported pairs of index one and three, through P5.

Geometry, in a parametrization without inverse polynomials (t = T/e, zeta = Z/e, e = 1 - c^2 = 1/v, M = m e):
    K = (T^2 - T - M)/(M c),   Z^2 = (1 - c^2)(T + M) - T^2,   D T = -n Z,   D Z = n (T - (1 - c^2)/2),
    x = -n sigma = n (T - 1) Z/(T^2 - T - M),     tau from Riccati (I2 free).
Then f = K (1 + sigma^2) + 1/K is affine in T (asserted): this is (J4).  E = (T - e/2) + i Z satisfies D E = i n E, so
the pair of index h is (a + i b) E^h, polynomial on this ring for h = 1 and h = 3.

Engine: X87's recurrence (swarm/X87/boozer.py) with Sources(r, dict(j4=0)).
usage: sinusoid.py [levels=2,3,4] [h ...]   prints every coefficient equation in the basis Z^i k^j Di^a T^b.
"""
import sys
import time
sys.path.insert(0, ".")
from flint import fmpq, fmpq_mpoly_ctx
from swarm.X87.boozer import AxisRing, Geometry, Sources, PROFILES, series
from swarm.X151.ellipse_direct import Family

PAIRS = ['aC', 'bC', 'a3C', 'b3C']
CONST = ['ci', 'Mi', 'ni', 'c', 'M', 'n']
AXIS = ['z', 'k', 'Di', 'T']


def ring(sign=1):
    r = AxisRing(AXIS + CONST + PAIRS)
    g = r.g
    z, k, Di, T, ci, Mi, ni, c, M, n = (g[s] for s in AXIS + CONST)
    N0 = T*T - T - M
    r.rules = [z*z - ((1 - c*c)*(T + M) - T*T), k*k - Mi*ci*N0, Di*N0 - 1, ci*c - 1, Mi*M - 1, ni*n - 1]
    r.derivatives.update(T=-n*z, z=n*(T - (1 - c*c)/2), k=-n*z*(2*T - 1)*k*Di/2, Di=n*z*(2*T - 1)*Di*Di)
    r.k, r.ki, r.nu, r.ni = k, k*M*c*Di, n, ni
    r.sigma = r.red(-sign*(T - 1)*z*Di)
    K = r.red(k*k)
    ric = r.red(r.D(r.sigma) + n*(1 + r.sigma**2 + r.ki**4))
    r.tau = r.red(g['I2'] - ric*K/2)
    f = r.red(K*(1 + r.sigma**2) + r.ki**2)
    r.f_affine = f
    return r


def forced(r, active):
    src = Sources(r, dict(j4=0))
    g = r.g
    xi, eta = g['T'] - (1 - g['c']**2)/2, g['z']
    assert not r.red(r.D(xi) + r.nu*eta) and not r.red(r.D(eta) - r.nu*xi)

    def term(j, h, key):
        a, b = g['a' + key], g['b' + key]
        for _ in range(h):
            a, b = r.red(a*xi - b*eta), r.red(a*eta + b*xi)
        assert not r.red(r.D(a) + h*r.nu*b) and not r.red(r.D(b) - h*r.nu*a)
        x, y = r.one, r.zero
        for _ in range(h):
            x, y = x*r.u - y*r.v, x*r.v + y*r.u
        f = r.red((x*a + y*b)*r.q**((j - h)//2))
        assert not r.red(r.D(f) + r.nu*r.angle(f))
        return f
    for h in active:
        src.beta[3] += term(3, h, 'C' if h == 1 else '3C')
    src.betaS = {d: series(r, src.beta, src.S, d) for d in range(5)}
    return src


class Sinusoid(Family):
    def __init__(self, active, sign=1):
        self.r = r = ring(sign)
        self.geo = Geometry(r, forced(r, active))
        self.geo.first()
        self.names = CONST + PROFILES + PAIRS
        self.ctx = c = fmpq_mpoly_ctx.get(self.names)
        self.g = g = dict(zip(self.names, c.gens()))
        self.idx = {t: i for i, t in enumerate(self.names)}
        self.rules = [g['ci']*g['c'] - 1, g['Mi']*g['M'] - 1, g['ni']*g['n'] - 1]
        self.Z, self.U = c.constant(0), c.constant(1)
        self.sub = dict(g)
        self.eqs, self.raw, self.moves = {}, {}, []
        self.mult = 'sinusoid'

    def invert(self, p):
        if len(p) != 1:
            return None
        (mon, c), = p.to_dict().items()
        if any(mon[6:]):
            return None
        return self.ctx.from_dict({mon[3:6] + mon[:3] + mon[6:]: 1/c})

    def collect(self, nm, f):
        r = self.r
        ax = [r.idx[s] for s in AXIS]
        own = [r.idx[s] for s in self.names]
        allowed = set(ax) | set(own)
        tmp = {}
        for mon, val in f.to_dict().items():
            assert all(e == 0 or i in allowed for i, e in enumerate(mon))
            key = (nm,) + tuple(mon[i] for i in ax)
            tmp.setdefault(key, {})[tuple(mon[i] for i in own)] = val
        return {k: self.ctx.from_dict(h) for k, h in sorted(tmp.items())}


if __name__ == '__main__':
    levels = [int(t) for t in sys.argv[1].split(',')] if len(sys.argv) > 1 else [2, 3, 4]
    active = [int(t) for t in sys.argv[2:]]
    t0 = time.time()
    f = Sinusoid(active)
    r = f.r
    print('f =', r.f_affine, flush=True)
    assert r.f_affine.degrees()[r.idx['Di']] == 0 and r.f_affine.degrees()[r.idx['T']] == 1
    print('tau =', r.tau, flush=True)
    for m in levels:
        f.add(m)
        print('level', m, 'done', round(time.time() - t0, 1), 's; equations', len(f.eqs), flush=True)
    import json
    out = {}
    for key, val in f.eqs.items():
        tags = [t for t in f.names if val.degrees()[f.idx[t]] > 0]
        out[' '.join(map(str, key))] = str(val)
        print('EQ', key, len(val), tags, str(val)[:160], flush=True)
    tag = ','.join(map(str, levels)) + '_' + ''.join(map(str, active))
    json.dump(dict(names=f.names, eqs=out), open(f'swarm/M278/review/rerun/sinusoid_eqs_{tag}.json', 'w'))
