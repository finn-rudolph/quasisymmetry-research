# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Referee's independent implementation of M80's integrality step (theorem.md Sec. 2, Steps 1-2, 4: Lemma V).
Own parser (term splitting + eval in python-flint), own Newton polygons (qhull facets turned into exact primitive
integer inner normals, each checked against the WHOLE support by a direct argmin), own initial forms (the edge set is
the argmin set over the whole support, not the hull), the OPPOSITE edge-parameter orientation t' = r^(w2) z^(-w1)
(so roots come out as reciprocals of M80's t), all chart transforms by python-flint substitution over Q
(not M80's binomial expansions), the unit tests on every coefficient mod l, and the axis tests.

Modes (one target U_m, one prime l, the decided file, M76's JSON factor files):
  global                       : directions w with min(w) < 0 (Lemma V on the original factors)
  at:r0,z0                     : points reducing to (r0, z0): f(r0 + x, z0 + y), w > 0
  infz:a/b                     : (x, y) = (r - a/b, 1/z), g = y^M f(a/b + x, 1/y), w > 0
  infpar:a/b                   : (u, y) = (1/r, r^2/z - a/b), g = u^N (a/b + y)^M f(1/u, 1/(u^2 (a/b + y))), w > 0
  blowup:r0,z0,a/b             : r = r0 + x, z = z0 + x (a/b + y), strict transform, w > 0
usage: ref_trop.py U1 l decided_file mode json_files..."""
import sys, json
from math import gcd
from fractions import Fraction
import numpy as np
from scipy.spatial import ConvexHull
from flint import fmpz_mpoly_ctx, fmpq_mpoly_ctx, Ordering, nmod_poly, fmpq

TG, L, DFILE, MODE = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
FILES = sys.argv[5:]
Zc = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex)
Qc = fmpq_mpoly_ctx.get(['x', 'y'], ordering=Ordering.lex)
r, z = Zc.gens()
x, y = Qc.gens()

def parse(s):
    s = s.strip()
    toks = s.replace(' - ', ' + -').split(' + ')
    f = Zc.from_dict({})
    for t in toks:
        t = t.strip()
        sg = 1
        if t.startswith('-'): sg, t = -1, t[1:]
        f = f + sg * eval(t.replace('^', '**'), {'r': r, 'z': z})
    return f

def canon(f):
    f = f.primitive()[1] if hasattr(f, 'primitive') else f
    d = f.to_dict()
    # sign: make the lex-leading coefficient positive
    lead = max(d)
    return f if int(d[lead]) > 0 else -f

def todict(f):
    return {tuple(int(t) for t in m): c for m, c in f.to_dict().items()}

DEC = set()
for ln in open(DFILE):
    ln = ln.split('#')[0].strip()
    if ln: DEC.add(str(canon(parse(ln))))

def transform(f):
    """returns the polynomial in (x, y) over Z (as dict) to test, or None if the factor has no point reducing to the
    origin (constant term an l-unit); asserts every coefficient an l-unit."""
    if MODE == 'global':
        d = {k: int(v) for k, v in todict(f).items()}
    else:
        kind, arg = MODE.split(':', 1)
        dz = todict(f)
        F = Qc.from_dict({k: fmpq(int(v)) for k, v in dz.items()})   # f(x, y) with x = r, y = z
        if kind == 'at':
            r0, z0 = [Fraction(a) for a in arg.split(',')]
            g = F.compose(x + fmpq(r0.numerator, r0.denominator), y + fmpq(z0.numerator, z0.denominator))
        elif kind == 'infz':
            a = Fraction(arg); M = max(k[1] for k in dz)
            # f(a + x, z) = sum_j c_j(x) z^j  ->  sum_j c_j(x) y^(M - j)
            G = F.compose(x + fmpq(a.numerator, a.denominator), y)
            g = Qc.from_dict({(k[0], M - k[1]): c for k, c in G.to_dict().items()})
        elif kind == 'infpar':
            T0 = Fraction(arg); N = max(k[0] + 2 * k[1] for k in dz); M = max(k[1] for k in dz)
            Ty = y + fmpq(T0.numerator, T0.denominator)
            g = Qc.from_dict({})
            for (a_, b_), c in dz.items():
                g = g + fmpq(int(c)) * x ** (N - a_ - 2 * b_) * Ty ** (M - b_)
        elif kind == 'blowup':
            r0s, z0s, ts = arg.split(','); r0, z0, t0 = Fraction(r0s), Fraction(z0s), Fraction(ts)
            g = F.compose(x + fmpq(r0.numerator, r0.denominator),
                          fmpq(z0.numerator, z0.denominator) + x * (fmpq(t0.numerator, t0.denominator) + y))
            gd = g.to_dict(); m = min(int(k[0]) for k in gd)
            g = Qc.from_dict({(int(k[0]) - m, int(k[1])): c for k, c in gd.items()})
        else:
            raise SystemExit('bad mode')
        gd = {tuple(int(t) for t in k): c for k, c in g.to_dict().items()}
        den = 1
        for c in gd.values(): den = den * int(c.q) // gcd(den, int(c.q))
        d = {k: int(c * den) for k, c in gd.items() if c != 0}
        if (0, 0) in d:
            assert d[(0, 0)] % L, 'constant term divisible by l but nonzero'
            return None, (False, False)
    assert all(v % L for v in d.values()), 'coefficient divisible by l'
    divx = all(k[0] >= 1 for k in d); divy = all(k[1] >= 1 for k in d)
    return d, (divx, divy)

def normals(d):
    """{w: E'(t) mod l} for every edge of the Newton polygon, w the primitive inner normal; E' in t' = r^(w2) z^(-w1)."""
    pts = np.array(sorted(d), dtype=float)
    P = sorted(d)
    if len(P) == 1: return {}
    # collinear?
    A0 = P[0]; dirs = {(p[0] - A0[0], p[1] - A0[1]) for p in P[1:]}
    v0 = next(iter(dirs))
    if all(v0[0] * v[1] - v0[1] * v[0] == 0 for v in dirs):
        g = gcd(abs(v0[0]), abs(v0[1])); n = (-v0[1] // g, v0[0] // g)
        cand = [n, (-n[0], -n[1])]
    else:
        H = ConvexHull(pts)
        cand = []
        for i, j in H.simplices:
            p, q = P[i], P[j]
            dx, dy = q[0] - p[0], q[1] - p[1]; g = gcd(abs(dx), abs(dy))
            n = (-dy // g, dx // g)
            vals = [n[0] * (s[0] - p[0]) + n[1] * (s[1] - p[1]) for s in P]
            if min(vals) < 0: n = (-n[0], -n[1])
            cand.append(n)
    out = {}
    for w in cand:
        vals = {s: w[0] * s[0] + w[1] * s[1] for s in P}
        mn = min(vals.values()); edge = [s for s in P if vals[s] == mn]
        assert len(edge) >= 2, ('not an edge', w)
        dv = (w[1], -w[0])   # opposite of M80's d = (-w2, w1)
        nn = dv[0] ** 2 + dv[1] ** 2
        ks = {s: (s[0] * dv[0] + s[1] * dv[1]) for s in edge}
        k0 = min(ks.values())
        cs = {}
        for s in edge:
            k, rem = divmod(ks[s] - k0, nn); assert rem == 0
            cs[k] = d[s] % L
        out[w] = nmod_poly([cs.get(k, 0) for k in range(max(cs) + 1)], L)
    return out

def rat(a):
    r0, r1 = L, a % L; s0, s1 = 0, 1
    while r1 * r1 * 2 > L:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
    return Fraction(r1, s1)

runs = [rr for fn in FILES for rr in json.load(open(fn))['runs'] if rr['target'] == TG]
orders = []
for rn in runs:
    S = []
    for s in rn['factors']:
        f = canon(parse(s))
        if str(f) in DEC: continue
        S.append(f)
    orders.append(S)
want = (lambda w: min(w) < 0) if MODE == 'global' else (lambda w: w[0] > 0 and w[1] > 0)
per = []; AX = []; nthru = []
for S in orders:
    Rs = {}; ax = [False, False]; nt = 0
    for f in S:
        d, dv = transform(f)
        if d is None: continue
        nt += 1
        ax[0] |= dv[0]; ax[1] |= dv[1]
        for w, E in normals(d).items():
            if want(w): Rs.setdefault(w, []).append(E)
    per.append(Rs); AX.append(ax); nthru.append(nt)
common = set(per[0])
for Rs in per[1:]: common &= set(Rs)
print('%s l=%d mode=%s: orders %d, undecided factors %s, factors through the point %s; common directions %s' % (
    TG, L, MODE, len(orders), [len(S) for S in orders], nthru if MODE != 'global' else '-', sorted(common)))
bad = 0
for w in sorted(common):
    G = None
    for Rs in per:
        Q = nmod_poly([1], L)
        for E in Rs[w]: Q = Q * E
        G = Q if G is None else G.gcd(Q)
    if G.degree() > 0:
        bad += 1
        fl = G.factor()[1]
        lin = [(str(rat(-int(f.coeffs()[0]) * pow(int(f.coeffs()[1]), -1, L))), e) for f, e in fl if f.degree() == 1]
        print('  w = %s: common roots of t\' = r^(w2) z^(-w1): gcd degree %d, linear roots %s, non-linear factors %d' % (
            w, G.degree(), lin, sum(1 for f, e in fl if f.degree() > 1)))
axflag = [n for i, n in enumerate('xy') if all(a[i] for a in AX)] if MODE != 'global' else []
print('  axis: orders with a factor divisible by x / y: %d / %d; flag %s' % (
    sum(a[0] for a in AX), sum(a[1] for a in AX), axflag or 'none'))
print('RESULT %s %s: %d directions with a common root%s' % (TG, MODE, bad, '; AXIS FLAG' if axflag else ''))
