"""M278. Literal P5 with a quadratic pair and FREE shear on the conic with omega = -n (lambda = -1).

M277 pairs.md (Theorem F): on conics, literal third order admits a second pair exactly at omega = n (the family
containing Sigma) and at omega = -n (pair free, on X31's surface H = 0). This run adds level 4 at omega = -n.
Pair: c + i d = (a2C + i b2C)(xi - i eta), since D(xi - i eta) = -2 i om (xi - i eta) = 2 i n (xi - i eta).
Prints the level-4 Laurent coefficients of highest weight; they are nonzero constants times om^3, with or without
the pair and for every shear, so this conic carries no literal fourth-order jet.
"""
import sys
sys.path.insert(0, "swarm/M278/review/rerun"); sys.path.insert(0, ".")
from flint import fmpq, fmpq_mpoly_ctx
from swarm.X87.boozer import Geometry, Sources, PROFILES, series
from swarm.X151.ellipse_direct import Family
import quad_shear as QS

PAIRS = QS.PAIRS


def forced(r):
    src = Sources(r, dict(j4=0))
    xi, eta = r.k**2 - r.g['A'], -r.k*r.g['w']*r.g['omi']
    a, b = r.red(r.g['a2C']*xi + r.g['b2C']*eta), r.red(-r.g['a2C']*eta + r.g['b2C']*xi)
    assert not r.red(r.D(a) + 2*r.nu*b) and not r.red(r.D(b) - 2*r.nu*a)
    f = r.red((r.u**2 - r.v**2)*a + 2*r.u*r.v*b)
    assert not r.red(r.D(f) + r.nu*r.angle(f))
    src.beta[2] += f
    src.betaS = {d: series(r, src.beta, src.S, d) for d in range(5)}
    return src


class Conic(Family):
    def __init__(self):
        self.mult = j = fmpq(-1)
        self.r = r = QS.ring(j)
        self.geo = Geometry(r, forced(r))
        self.geo.first()
        self.names = ['Ai', 'omi', 'A', 'om'] + PROFILES + PAIRS
        self.ctx = c = fmpq_mpoly_ctx.get(self.names)
        self.g = g = dict(zip(self.names, c.gens()))
        self.idx = {t: i for i, t in enumerate(self.names)}
        self.rules = [g['Ai']*g['A'] - 1, g['omi']*g['om'] - 1]
        self.Z, self.U = c.constant(0), c.constant(1)
        self.sub = dict(g)
        self.eqs, self.raw, self.moves = {}, {}, []


f = Conic()
f.add(2); f.add(3)
print('--- levels 2, 3 (third order), before pivots: equations', len(f.eqs))
f.auto("b11 b20 b02 pp c21 c30 c12 I4 j2")
f.show(300)
f.add(4)
print('--- level 4: coefficients of highest weight')
top = {}
for (nm, j, i), val in f.eqs.items():
    if nm in ('C42', 'C43', 'Q4'):
        top.setdefault(nm, []).append((j + i, j, i, val))
bad = False
for nm, lst in top.items():
    lst.sort(key=lambda t: -t[0])
    for wgt, j, i, val in lst[:3]:
        tags = [t for t in f.names if val.degrees()[f.idx[t]] > 0]
        print('EQ', (nm, j, i), 'terms', len(val), tags, '::', str(val)[:200])
        if set(tags) <= {'om', 'omi', 'A', 'Ai'} and len(val) == 1:
            bad = True
assert bad
print('PASS: a level-4 coefficient is a nonzero monomial in om, A: no literal fourth-order jet on the omega = -n conic')
