"""M278. Convention probe: quadratic-first transport with FREE shear on the matched conic (lambda = n/omega = 1).

X166 core.md Sec. 2 forces j2 = 0 here from the degree-4 radial force equation (solvability of beta_4), which is not
one of the P5 rows (they read beta through degree 3). This run imposes only the P5 rows, to see what the literal
jet (beta through 3, no solvability at degree 4) would allow. Pair: (c + i d) = (a2C + i b2C) Z, Z = xi + i eta.
"""
import sys
sys.path.insert(0, "swarm/M278/review/rerun"); sys.path.insert(0, ".")
import sympy as s
from flint import fmpq, fmpq_mpoly_ctx
from swarm.X87.boozer import AxisRing, Geometry, Sources, PROFILES, series
from swarm.X151.ellipse_direct import Family
import conic_solve as CSV

PAIRS = ['a2C', 'b2C']
A, v, W = s.symbols('A v W')


def ring(m):
    r = AxisRing(["w", "L", "omi", "k", "om", "A"] + PAIRS)
    w, L, oi, k, om, A_ = (r.g[t] for t in ("w", "L", "omi", "k", "om", "A"))
    r.rules = [w*w - om**2*(2*A_ - k*k - L*L), L*k - 1, oi*om - 1]
    r.derivatives.update(w=om**2*(-k + L**3), k=w, L=-L**2*w)
    r.k, r.ki, r.nu, r.ni = k, L, m*om, oi/m
    r.sigma = L*w*oi
    r.tau = r.g["I2"] + (1 - m)*om*A_ - om*L**2
    return r


def forced(r, m, shear):
    src = Sources(r, dict(j4=0) if shear else dict(j2=0, j4=0))
    xi, eta = r.k**2 - r.g['A'], -r.k*r.g['w']*r.g['omi']
    a, b = r.red(r.g['a2C']*xi - r.g['b2C']*eta), r.red(r.g['a2C']*eta + r.g['b2C']*xi)
    assert not r.red(r.D(a) + 2*r.nu*b) and not r.red(r.D(b) - 2*r.nu*a)
    f = r.red((r.u**2 - r.v**2)*a + 2*r.u*r.v*b)
    assert not r.red(r.D(f) + r.nu*r.angle(f))
    src.beta[2] += f
    src.betaS = {d: series(r, src.beta, src.S, d) for d in range(5)}
    return src


class Conic(Family):
    def __init__(self, shear=True):
        self.mult = j = fmpq(1)
        self.r = r = ring(j)
        self.geo = Geometry(r, forced(r, j, shear))
        self.geo.first()
        self.names = ['Ai', 'omi', 'A', 'om'] + PROFILES + PAIRS
        self.ctx = c = fmpq_mpoly_ctx.get(self.names)
        self.g = g = dict(zip(self.names, c.gens()))
        self.idx = {t: i for i, t in enumerate(self.names)}
        self.rules = [g['Ai']*g['A'] - 1, g['omi']*g['om'] - 1]
        self.Z, self.U = c.constant(0), c.constant(1)
        self.sub = dict(g)
        self.eqs, self.raw, self.moves = {}, {}, []


if __name__ == '__main__':
    shear = (sys.argv[1:] != ['noshear'])
    f = Conic(shear)
    f.add(2); f.add(3)
    f.auto("b11 b20 b02 pp c21 c30 c12 I4 j2 a2C b2C")
    f.show(600)
    f.add(4)
    f.auto("e31 e13 e22 e40 e04 pp2 j2 a2C b2C")
    print('--- after level 4')
    for key, val in f.eqs.items():
        tags = [t for t in f.names if val.degrees()[f.idx[t]] > 0]
        e = s.factor(CSV.expr(f, val, 1))
        print('EQ', key, len(val), tags, '::', str(e)[:700], flush=True)
    for nm in ('j2', 'a2C', 'b2C', 'pp'):
        print(nm, '=', str(s.factor(CSV.expr(f, f.sub[nm], 1)))[:500])
