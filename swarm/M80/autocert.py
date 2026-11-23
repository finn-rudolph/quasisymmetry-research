# Last updated 2026-11-23 11:52 by M80 (Claude Opus 5.5)
"""Automatic version of certify.sh (theorem.md Steps 1-4) for any set of chart orders: the obstruction points are
found by the program instead of a fixed list.
 - Steps 1-2: global tropical test (tropint.rays, Lemma V); every common (ray w, rational edge root t0) is examined in
   the toric chart (u, y) = (r^a z^b, r^d1 z^d2 - t0) (d = (-w2, w1), (a, b) completing d to a unimodular basis with
   a w1 + b w2 > 0; points of direction w with angular component t0 go to the origin) by the recursive local test
   below. Non-rational edge roots are flagged (not handled).
 - Step 3: floc.py (subprocess) for the enumeration and ranks.
 - Step 4: every low-rank orbit, reconstructed as a rational point (r0, z0), gets the recursive local test of the
   translates f(r0 + x, z0 + y).
 Recursive local test at the origin (polynomials with unit coefficients, asserted; those with a unit constant term
 dropped): rays w in the open positive quadrant present in every order with a common edge root t1 -> toric chart
 (u, y) = (x^a y^b, x^d1 y^d2 - t1), strict transforms (divide by the largest power of u), recurse (depth <= 4);
 axis cases (y = 0 exactly; x = 0 exactly unless excluded by the caller) need one order without an axis factor.
usage: autocert.py l rho decided_file 'U1,U2,U3' json_files... [--minor]   (json in chart2_elim.py's format;
--minor: floc.py tests a fixed RHO x RHO minor first, for large residue fields)"""
import sys, json, re, subprocess, time
from math import gcd, lcm
from fractions import Fraction
from flint import nmod_poly, fmpq_mpoly_ctx, fmpq, Ordering
L = int(sys.argv[1]); RHO = sys.argv[2]; DFILE = sys.argv[3]; TGS = sys.argv[4].split(','); FILES = sys.argv[5:]
EXTRA = ['--minor'] if '--minor' in FILES else []; FILES = [f for f in FILES if f != '--minor']  # passed to floc.py
argv0 = sys.argv
sys.argv = ['tropint.py', 'U1', str(L), DFILE] + FILES
src = open('swarm/M80/tropint.py').read(); src = src[:src.index('DEC = {key(parse(')]
T = {}; exec(compile(src, 'tropint_head', 'exec'), T)
sys.argv = argv0
rays, parse, key = T['rays'], T['parse'], T['key']
Q = fmpq_mpoly_ctx.get(['x', 'y'], ordering=Ordering.lex)
X, Y = Q.gens()

def rr(a, m=L):
    r0, r1 = m, a % m; s0, s1 = 0, 1
    while r1 * r1 * 2 > m:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
    return Fraction(r1, s1)

def unimod(w):
    """d = (-w2, w1) and (a, b) with a w1 + b w2 = 1, so that [[a, b], [d1, d2]] has determinant 1."""
    def eg(p, q):  # x p + y q = g = gcd(|p|, |q|) >= 0
        if q == 0: return (1 if p >= 0 else -1, 0, abs(p))
        x, y, g = eg(q, p % q); return (y, x - (p // q) * y, g)
    a, b, g = eg(w[0], w[1]); assert g == 1 and a * w[0] + b * w[1] == 1
    d = (-w[1], w[0])
    assert a * d[1] - b * d[0] == 1
    return d, (a, b)

def toric(dd, w, t1):
    """dd: integer dict {(i, j): c} in (x, y) (or (r, z)); returns the integer dict of the strict transform in the chart
    u = x^a y^b, T = x^d1 y^d2, y' = T - t1 (t1 Fraction)."""
    d, (a, b) = unimod(w)
    # u = x^a y^b, T = x^d1 y^d2 (determinant 1)  =>  x = u^d2 T^-b, y = u^-d1 T^a
    alpha, beta, gamma, delta = d[1], -b, -d[0], a
    terms = {}
    for (i, j), c in dd.items():
        eu = i * alpha + j * gamma; eT = i * beta + j * delta
        terms[(eu, eT)] = terms.get((eu, eT), 0) + c
    mu = min(k[0] for k in terms); mT = min(k[1] for k in terms)
    g = Q.from_dict({(k[0] - mu, k[1] - mT): v for k, v in terms.items() if v})
    g = g.compose(X, Y + fmpq(t1.numerator, t1.denominator))
    gd = {tuple(int(t) for t in m): c for m, c in g.to_dict().items()}
    m0 = min(k[0] for k in gd)
    den = lcm(*[int(c.q) for c in gd.values()])
    return {(k[0] - m0, k[1]): int(c * den) for k, c in gd.items()}

def shift(dd, r0, z0):
    g = Q.from_dict(dict(dd)).compose(X + fmpq(r0.numerator, r0.denominator), Y + fmpq(z0.numerator, z0.denominator))
    gd = {tuple(int(t) for t in m): c for m, c in g.to_dict().items()}
    den = lcm(*[int(c.q) for c in gd.values()])
    return {k: int(c * den) for k, c in gd.items()}

def through0(polys):
    """keep the polynomials through the origin mod l; assert exactness (unit coefficients)."""
    out = []
    for s, d in polys:
        if (0, 0) in d and d[(0, 0)] % L: continue
        assert all(c % L for c in d.values()), 'coefficient divisible by l (%s)' % s[:40]
        out.append((s, d))
    return out

def common(orders, want):
    R = []
    for P in orders:
        Rs = {}
        for s, d in P:
            for w, E in rays(d).items():
                if want(w): Rs.setdefault(w, []).append(E)
        R.append(Rs)
    com = set(R[0])
    for Rs in R[1:]: com &= set(Rs)
    out = []
    for w in sorted(com):
        G = None
        for Rs in R:
            Qp = nmod_poly([1], L)
            for E in Rs[w]: Qp = Qp * E
            G = Qp if G is None else G.gcd(Qp)
            if G.degree() == 0: break
        if G.degree() > 0: out.append((w, G))
    return out

LOG = []
def local(orders, label, depth=0, xaxis=True):
    """orders: list (per order) of lists (s, dict) of local polynomials (already through the origin)."""
    ok = True
    if any(not P for P in orders):
        LOG.append('%s%s: some order has no factor through the point -> excluded' % ('  ' * depth, label)); return True
    for ax, test in (('y', lambda d: all(k[1] >= 1 for k in d)), ('x', lambda d: all(k[0] >= 1 for k in d))):
        if ax == 'x' and not xaxis: continue
        if all(any(test(d) for s, d in P) for P in orders):
            LOG.append('%s%s: AXIS %s covered in every order' % ('  ' * depth, label, ax)); ok = False
    bad = common(orders, lambda w: w[0] > 0 and w[1] > 0)
    if not bad:
        LOG.append('%s%s: no common local ray with a common edge root -> holds' % ('  ' * depth, label)); return ok
    for w, G in bad:
        fl = G.factor()[1]
        if any(f.degree() > 1 for f, e in fl) or depth >= 4:
            LOG.append('%s%s: w = %s, non-rational root or depth limit -> NOT HANDLED' % ('  ' * depth, label, w)); ok = False; continue
        for f, e in fl:
            t1 = rr(-int(f[0]))
            LOG.append('%s%s: w = %s common root t = %s -> toric chart' % ('  ' * depth, label, w, t1))
            sub = [through0([(s, toric(d, w, t1)) for s, d in P]) for P in orders]
            ok &= local(sub, '%s/[%s,%s]' % (label, w, t1), depth + 1, xaxis=False)
    return ok

DEC = {key(parse(l.split('#')[0].strip())) for l in open(DFILE) if l.split('#')[0].strip()}
allruns = [r for fn in FILES for r in json.load(open(fn))['runs']]
verdict = {}
for TG in TGS:
    t0 = time.time(); LOG.clear()
    runs = [r for r in allruns if r['target'] == TG]
    assert all(r['last_row_e_u'] for r in runs)
    SETS = []
    for r in runs:
        S = []
        for s in r['factors']:
            d = parse(s)
            if key(d) in DEC: continue
            assert all(c % L for c in d.values()), 'coefficient divisible by l'
            S.append((s, d))
        SETS.append(S)
    ok = True
    # Steps 1-2
    for w, G in common(SETS, lambda w: min(w) < 0):
        fl = G.factor()[1]
        if any(f.degree() > 1 for f, e in fl):
            LOG.append('global w = %s: non-rational common edge root -> NOT HANDLED' % (w,)); ok = False; continue
        for f, e in fl:
            t0_ = rr(-int(f[0]))
            LOG.append('global w = %s common root t = %s -> toric chart' % (w, t0_))
            sub = [through0([(s, toric(d, w, t0_)) for s, d in P]) for P in SETS]
            ok &= local(sub, 'inf[%s,%s]' % (w, t0_), 1, xaxis=False)
    # Step 3
    tmpd = 'swarm/M80/scratch'
    fl_out = subprocess.run(['.venv/bin/python', 'swarm/M80/floc.py', TG, str(L), RHO, DFILE] + FILES + EXTRA,
                            capture_output=True, text=True).stdout
    open('%s/autocert_floc_%s_%d.log' % (tmpd, TG, L), 'w').write(fl_out)
    last = [l for l in fl_out.split('\n') if 'point orbits of F' in l][-1]
    import ast
    flags = ast.literal_eval(last[last.index('flags: ') + 7: last.rindex(';')])
    other = [f for f in flags if f[0] != 'LOWRANK']
    if other: ok = False; LOG.append('floc flags: %s' % other)
    pts = set()
    for f in flags:
        if f[0] != 'LOWRANK': continue
        er, eh = f[2].replace(' ', ''), f[3].replace(' ', '')
        def root(p):
            if p == 'x': return Fraction(0)
            if p.startswith('x+') and p[2:].isdigit(): return rr(-int(p[2:]))
            return None
        a, b = root(er), root(eh)
        if a is None or b is None: ok = False; LOG.append('low-rank orbit not rational: %s' % (f,)); continue
        pts.add((a, b))
    # Step 4
    for (a, b) in sorted(pts):
        sub = [through0([(s, shift(d, a, b)) for s, d in P]) for P in SETS]
        chart_r = a not in (0, -8, -16, 2, 8)
        ok &= local(sub, 'pt(%s,%s)' % (a, b), 1, xaxis=chart_r or True)
    print('%s mod %d: %s; floc: %s; low-rank points %s; %.0fs' % (TG, L, 'CERTIFIED' if ok else 'NOT certified',
          last[:last.index(';')], sorted((str(a), str(b)) for a, b in pts), time.time() - t0), flush=True)
    for l in LOG: print('   ' + l, flush=True)
    verdict[TG] = ok
print('autocert: certificate complete for %s: %s' % (','.join(TGS), all(verdict.values())), flush=True)
