"""M277. Literal P4 on a conic with transported pairs AND free shear j2 (answer to ORCH/M278, INBOX 07:55).

Conventions.
  literal   : only the rows Q2, C32, Q3 (they read beta through degree 2).  Pairs and j2 are independent unknowns.
  plateau   : X162's raw(plateau=True): a pair is admitted only with j2 = 0 (c03 = 0 gauge).
  radial    : literal + solvability, in periodic functions, of the radial force equation (X166 core.md (3))
              (D + omega R) H = p_psi (S - S_*) through degree b_* = 3 (b_* = 5 if pp = 0).  A pair of degree j
              with j + 2 <= b_* then forces j2 = 0: the first pair always, the second pair only if pp = 0.
This script computes the literal convention; the other two are read off from its output.

Engine: X87's Cartesian recurrence (swarm/X87/boozer.py) on the conic differential ring (as X158/conic.py and
M278/conic_shear.py), Family solver of X151/ellipse_direct.py.  lambda = n/omega.
A pair of angular index h on the conic is periodic iff d = lambda h/2 is an integer; then
    (a + i b)(l) = (aC + i bC) (xi + i eta)^d,   xi + i eta = (K - A) + i(-k k'/om) = e exp(2 i om l)
(conjugate for d < 0).  First pair (h = 1) goes into beta_1, second pair (h = 2) into beta_2.

usage: swarm/sw run M277 swarm/M277/pairs_shear.py LAMBDA PAIRS [noshear]
       LAMBDA = n/omega as a fraction, PAIRS = 1, 2 or 12
Output: the pivots (constants solved), the unsolved unknowns, and every remaining Laurent coefficient equation,
factored, in A, W = omega, I2 and the pair amplitudes.
"""
import sys
sys.path.insert(0, ".")
import sympy as s
from flint import fmpq, fmpq_mpoly_ctx
from swarm.X87.boozer import AxisRing, Geometry, Sources, PROFILES, series
from swarm.X151.ellipse_direct import Family

PAIRS = ['a1C', 'b1C', 'a2C', 'b2C']


def ring(m):
    r = AxisRing(["w", "L", "omi", "k", "om", "A"] + PAIRS)
    w, L, oi, k, om, A = (r.g[t] for t in ("w", "L", "omi", "k", "om", "A"))
    r.rules = [w*w - om**2*(2*A - k*k - L*L), L*k - 1, oi*om - 1]
    r.derivatives.update(w=om**2*(-k + L**3), k=w, L=-L**2*w)
    r.k, r.ki, r.nu, r.ni = k, L, m*om, oi/m
    r.sigma = L*w*oi
    r.tau = r.g["I2"] + (1 - m)*om*A - om*L**2
    return r


def forced(r, m, active, shear):
    src = Sources(r, dict(j4=0) if shear else dict(j2=0, j4=0))
    xi, eta = r.k**2 - r.g['A'], -r.k*r.g['w']*r.g['omi']
    assert not r.red(r.D(xi) + 2*r.g['om']*eta) and not r.red(r.D(eta) - 2*r.g['om']*xi)
    for h in active:
        d = m*h/2
        assert d.denominator == 1, "pair not periodic on the conic"
        d = int(d.numerator)
        a, b = r.g[f'a{h}C'], r.g[f'b{h}C']
        for _ in range(abs(d)):
            if d > 0:
                a, b = r.red(a*xi - b*eta), r.red(a*eta + b*xi)
            else:
                a, b = r.red(a*xi + b*eta), r.red(-a*eta + b*xi)
        assert not r.red(r.D(a) + h*r.nu*b) and not r.red(r.D(b) - h*r.nu*a)
        x, y = r.one, r.zero
        for _ in range(h):
            x, y = x*r.u - y*r.v, x*r.v + y*r.u
        f = r.red(x*a + y*b)
        assert not r.red(r.D(f) + r.nu*r.angle(f))
        src.beta[h] += f
    src.betaS = {d: series(r, src.beta, src.S, d) for d in range(5)}
    return src


class Conic(Family):
    def __init__(self, m, active, shear=True):
        self.mult = m
        self.r = r = ring(m)
        self.geo = Geometry(r, forced(r, m, active, shear))
        self.geo.first()
        self.names = ['Ai', 'omi', 'A', 'om'] + PROFILES + PAIRS
        self.ctx = c = fmpq_mpoly_ctx.get(self.names)
        self.g = g = dict(zip(self.names, c.gens()))
        self.idx = {t: i for i, t in enumerate(self.names)}
        self.rules = [g['Ai']*g['A'] - 1, g['omi']*g['om'] - 1]
        self.Z, self.U = c.constant(0), c.constant(1)
        self.sub = dict(g)
        self.eqs, self.raw, self.moves = {}, {}, []


A, W = s.symbols('A W', positive=True)


def expr(f, p):
    env = {name: s.Symbol(name) for name in f.names}
    env.update(Ai=1/A, omi=1/W, om=W, A=A)
    def term(mon, c):
        return s.Rational(int(c.p), int(c.q))*s.prod(env[name]**i for name, i in zip(f.names, mon) if i)
    return s.expand(sum(term(mon, c) for mon, c in p.to_dict().items()))


if __name__ == '__main__':
    lam = fmpq(*map(int, sys.argv[1].split('/'))) if '/' in sys.argv[1] else fmpq(int(sys.argv[1]))
    active = [int(ch) for ch in sys.argv[2]]
    shear = 'noshear' not in sys.argv[3:]
    print(f"lambda = n/omega = {lam}, pairs {active}, shear {'free' if shear else 'zero (plateau)'}; "
          f"n = lambda W, I2 = J + (n - W) A", flush=True)
    f = Conic(lam, active, shear)
    f.add(2); f.add(3)
    order = "b11 c21 b02 b20 pp c12 I4 c30" + (" j2" if shear else "") + "".join(f" a{h}C b{h}C" for h in active)
    if 'pairsfirst' in sys.argv[3:]:
        order = "b11 c21 b02 b20 pp c12 I4 c30" + "".join(f" a{h}C b{h}C" for h in active) + (" j2" if shear else "")
    f.auto(order)
    print('--- remaining equations (all must vanish):')
    for key, val in f.eqs.items():
        tags = [t for t in f.names if val.degrees()[f.idx[t]] > 0]
        print('EQ', key, len(val), tags, '::', str(s.factor(expr(f, val)))[:900], flush=True)
    import json
    tag = f"{sys.argv[1].replace('/', 'over')}_{sys.argv[2]}_{'shear' if shear else 'plateau'}"
    json.dump(dict(lam=sys.argv[1], pairs=active, shear=shear, moves=[[f"{k[0]}[{int(k[1])},{int(k[2])}]", n] for k, n in f.moves],
                   solved={nm: str(expr(f, f.sub[nm])) for nm in f.names[4:] if f.sub[nm] != f.g[nm]},
                   eqs={f"{k[0]}[{int(k[1])},{int(k[2])}]": str(expr(f, v)) for k, v in f.eqs.items()}),
              open(f"swarm/M277/pairs/pairs_{tag}.json", "w"), indent=1)
    print('--- solved:')
    for nm in ["b11", "c21", "b02", "b20", "pp", "c12", "I4", "c30", "j2"] + [f"{c}{h}C" for h in active for c in "ab"]:
        if nm in f.sub:
            print(nm, '=', str(s.factor(expr(f, f.sub[nm])))[:700], flush=True)
