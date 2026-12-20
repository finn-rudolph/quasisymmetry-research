"""M278. Cubic-first transport on the conic K = A + sqrt(A^2-1) cos(2 om (l-l0)) with FREE shear j2, through P5.

Engine: X87's Cartesian recurrence (swarm/X87/boozer.py) on the conic differential ring of X158/conic.py, with
Sources(r, dict(j4=0)): j2 stays a free profile constant (X158 set j2 = 0). The homogeneous cubic pair(s) are added
to beta_3 before the degree-4 reconstruction, exactly as in X158/conic.py. Only levels 2..4 (P5) are imposed.

usage: conic_shear.py LAMBDA [h ...]     LAMBDA = n/omega as a fraction, h = active cubic indices (1 and/or 3)
Prints every P5 Laurent coefficient equation after the lower pivots.
"""
import sys
sys.path.insert(0, "swarm/X158")
sys.path.insert(0, ".")
from flint import fmpq, fmpq_mpoly_ctx
from swarm.X87.boozer import AxisRing, Geometry, Sources, PROFILES, series
from swarm.X151.ellipse_direct import Family

PAIRS = ['aC', 'bC', 'a3C', 'b3C']


def ring(m):
    r = AxisRing(["w", "L", "omi", "k", "om", "A"] + PAIRS)
    w, L, oi, k, om, A = (r.g[s] for s in ("w", "L", "omi", "k", "om", "A"))
    r.rules = [w*w - om**2*(2*A - k*k - L*L), L*k - 1, oi*om - 1]
    r.derivatives.update(w=om**2*(-k + L**3), k=w, L=-L**2*w)
    r.k, r.ki, r.nu, r.ni = k, L, m*om, oi/m
    r.sigma = L*w*oi
    r.tau = r.g["I2"] + (1 - m)*om*A - om*L**2
    return r


def forced(r, m, active, shear=True):
    src = Sources(r, dict(j4=0) if shear else dict(j2=0, j4=0))
    xi, eta = r.k**2 - r.g['A'], -r.k*r.g['w']*r.g['omi']
    assert not r.red(r.D(xi) + 2*r.g['om']*eta)
    assert not r.red(r.D(eta) - 2*r.g['om']*xi)

    def term(j, h, key):
        d = m*h/2
        assert d.denominator == 1, "pair not periodic on the conic"
        d = int(d)
        a, b = r.g['a' + key], r.g['b' + key]
        for _ in range(d):
            a, b = r.red(a*xi - b*eta), r.red(a*eta + b*xi)
        assert not r.red(r.D(a) + h*r.nu*b)
        assert not r.red(r.D(b) - h*r.nu*a)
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


class Conic(Family):
    def __init__(self, j, active, shear=True):
        self.mult = j
        self.r = r = ring(j)
        self.geo = Geometry(r, forced(r, j, active, shear))
        self.geo.first()
        self.names = ['Ai', 'omi', 'A', 'om'] + PROFILES + PAIRS
        self.ctx = c = fmpq_mpoly_ctx.get(self.names)
        self.g = g = dict(zip(self.names, c.gens()))
        self.idx = {t: i for i, t in enumerate(self.names)}
        self.rules = [g['Ai']*g['A'] - 1, g['omi']*g['om'] - 1]
        self.Z, self.U = c.constant(0), c.constant(1)
        self.sub = dict(g)
        self.eqs = {}
        self.raw = {}
        self.moves = []


LOWER = [
    (('Q2', 1, 1), 'b11'), (('C32', 1, 1), 'c21'), (('Q2', 2, 0), 'b02'),
    (('C32', 2, 0), 'b20'), (('Q3', 2, 0), 'c12'), (('Q2', 0, 0), 'pp'),
    (('C32', 0, 0), 'I4'), (('Q3', 0, 0), 'c30')]


def build(lam, active, shear=True, lower=LOWER):
    f = Conic(lam, active, shear)
    f.add(2)
    f.add(3)
    for key, name in lower:
        f.pivot(key, name)
    f.add(4)
    return f


if __name__ == '__main__':
    lam = fmpq(*map(int, sys.argv[1].split('/'))) if '/' in sys.argv[1] else fmpq(int(sys.argv[1]))
    active = [int(s) for s in sys.argv[2:]] or [1]
    f = build(lam, active)
    for key, val in f.eqs.items():
        tags = [t for t in f.names if val.degrees()[f.idx[t]] > 0]
        print('EQ', key, len(val), tags, str(val)[:300], flush=True)
