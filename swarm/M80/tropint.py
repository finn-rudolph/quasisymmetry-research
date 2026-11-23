# Last updated 2026-11-23 11:29 by M80 (Claude Opus 5.5)
"""Integrality certificate (exact, mod l) for the points of F' (Theorem B's F minus the decided curves), and the
analogous local test at a given point (r0, z0).

Fact used (ultrametric argument): let f in Z[r, z] have no coefficient divisible by l, let P be a prime above l of a
number field, and p = (r_p, z_p) with r_p z_p != 0 and f(p) = 0. Put w = (v_P(r_p), v_P(z_p)). Then the minimum of
a w1 + b w2 over the support of f is attained at least twice, i.e. w lies on a ray of the tropical curve of f (inner
normal of an edge of the Newton polygon), and t = ac(r_p)^d1 ac(z_p)^d2 (d = (-w2, w1), ac = angular component in
the residue field) is a nonzero root of the edge polynomial E_{f,w}(t) mod l.
Hence: if p is in F' and not P-integral (min w < 0), then w is a common ray of a factor of EVERY order (the base order
too), with a common root t. If for every direction w with min(w) < 0 the gcd over the orders s of
prod_{psi in S_s, w ray of psi} E_{psi,w}(t) is 1 (mod l), every point of F' is integral at every prime above l.
Local version at a point q = (r0, z0) (integers): the same with f(r0 + x, z0 + y) and w in the open positive quadrant
(points reducing to q). Axis cases (x_p = 0 or y_p = 0 exactly): a factor g with g(x, 0) not identically 0 has unit
coefficients there, so g(x, 0) has no nonzero root of positive valuation (flat Newton polygon); hence such a point is
excluded as soon as ONE order has no factor through q divisible by y (resp. x); this is checked (flag 'axis').
Factors with f(q) a unit are skipped (no point of them reduces to q).
Point at infinity (r0, z = oo), r0 = a/b rational (--infz a/b): the same with g(x, y) = b^deg y^M f(r0 + x, 1/y).
Point at infinity of direction (-1, -2) (--infpar a/b): toric chart (u, T) = (1/r, r^2/z), the point (u, T) = (0, a/b);
g(u, y) = b^M sum c_ab u^(N - a - 2b) (a/b + y)^(M - b), N = max(a + 2b), M = max b.
Blow-up (--blowup r0,z0,a/b): points reducing to (r0, z0) with (z - z0)/(r - r0) reducing to a/b (a common tangent
direction left by --at): chart r = r0 + x, z = z0 + x (a/b + y), strict transform f(...)/x^m (m = the largest power
of x dividing it), times b^deg; local test at (x, y) = (0, 0) (x_p != 0 on the chart since r0 is a chart unit root).
usage: tropint.py U1|U2|U3 l decided_file json_files... [--at r0,z0 | --infz a/b | --infpar a/b | --blowup r0,z0,a/b]"""
import sys, json, re
from math import gcd
from flint import nmod_poly, fmpz_mpoly_ctx, Ordering

TG = sys.argv[1]; L = int(sys.argv[2]); DFILE = sys.argv[3]
AT = None; INFZ = None
args = sys.argv[4:]
if '--at' in args:
    i = args.index('--at'); AT = tuple(int(x) for x in args[i + 1].split(',')); args = args[:i] + args[i + 2:]
INFP = None; BLOW = None
if '--blowup' in args:
    i = args.index('--blowup'); r0s, z0s, ts = args[i + 1].split(','); a, b = (ts.split('/') + ['1'])[:2]
    BLOW = (int(r0s), int(z0s), int(a), int(b)); args = args[:i] + args[i + 2:]
if '--infpar' in args:
    i = args.index('--infpar'); a, b = (args[i + 1].split('/') + ['1'])[:2]; INFP = (int(a), int(b)); args = args[:i] + args[i + 2:]
if '--infz' in args:
    i = args.index('--infz'); a, b = (args[i + 1].split('/') + ['1'])[:2]; INFZ = (int(a), int(b)); args = args[:i] + args[i + 2:]
FILES = args

def parse(s):
    d = {}
    for sign, body in re.findall(r'([+-]?)\s*([^+-]+)', s.replace(' ', '')):
        co = -1 if sign == '-' else 1; er = ez = 0
        for fac in body.split('*'):
            if fac.startswith('r'): er += int(fac.split('^')[1]) if '^' in fac else 1
            elif fac.startswith('z'): ez += int(fac.split('^')[1]) if '^' in fac else 1
            else: co *= int(fac)
        d[(er, ez)] = d.get((er, ez), 0) + co
    return {k: v for k, v in d.items() if v}
def key(d):
    return min(tuple(sorted(d.items())), tuple(sorted((k, -v) for k, v in d.items())))

Zc = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex)
def shift(d, r0, z0):
    f = Zc.from_dict(d)
    r, z = Zc.gens()
    g = f.compose(r + r0, z + z0)
    return {tuple(int(x) for x in m): int(c) for m, c in g.to_dict().items() if int(c)}

def infz(d, a, b):
    """b^D y^M f(a/b + x, 1/y) as an integer dict {(i, j): c} in (x, y); D = deg_r f, M = deg_z f."""
    from fractions import Fraction
    from math import comb
    D = max(er for er, ez in d); M = max(ez for er, ez in d)
    out = {}
    for (er, ez), c in d.items():
        for i in range(er + 1):  # (a/b + x)^er = sum comb(er, i) x^i (a/b)^(er-i)
            v = c * comb(er, i) * a ** (er - i) * b ** (D - er + i)
            if v: out[(i, M - ez)] = out.get((i, M - ez), 0) + v
    return {k: v for k, v in out.items() if v}

def blowup(d, r0, z0, a, b):
    from flint import fmpq_mpoly_ctx, fmpq
    from math import lcm
    Q = fmpq_mpoly_ctx.get(['x', 'y'], ordering=Ordering.lex)
    x, y = Q.gens()
    f = Q.from_dict({k: v for k, v in d.items()})
    g = f.compose(x + r0, z0 + x * (fmpq(a, b) + y))
    gd = {tuple(int(t) for t in m): c for m, c in g.to_dict().items()}
    m = min(k[0] for k in gd)
    den = lcm(*[int(c.q) for c in gd.values()])
    return {(k[0] - m, k[1]): int(c * den) for k, c in gd.items()}

def infpar(d, a0, b0):
    from math import comb
    N = max(a + 2 * b for a, b in d); M = max(b for a, b in d)
    out = {}
    for (a, b), c in d.items():
        e = M - b
        for j in range(e + 1):  # (a0/b0 + y)^e
            v = c * comb(e, j) * a0 ** (e - j) * b0 ** (M - e + j)
            if v: out[(N - a - 2 * b, j)] = out.get((N - a - 2 * b, j), 0) + v
    return {k: v for k, v in out.items() if v}

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2: return pts
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]  # counterclockwise

def rays(d):
    """{w (primitive inner normal of an edge): edge polynomial mod l (nmod_poly in t, t = x^d1 y^d2, d = (-w2, w1))}"""
    pts = list(d)
    H = hull(pts)
    edges = []
    if len(H) == 1: return {}
    if len(H) == 2:  # collinear support: both normals of the segment
        A, B = H
        edges = [(A, B), (B, A)]
    else:
        edges = [(H[i], H[(i + 1) % len(H)]) for i in range(len(H))]
    out = {}
    for A, B in edges:
        dx, dy = B[0] - A[0], B[1] - A[1]
        n = (-dy, dx); g = gcd(abs(n[0]), abs(n[1])); w = (n[0] // g, n[1] // g)
        dvec = (-w[1], w[0])
        on = [P for P in pts if (P[0] - A[0]) * w[0] + (P[1] - A[1]) * w[1] == 0]
        proj = {P: P[0] * dvec[0] + P[1] * dvec[1] for P in on}
        p0 = min(proj.values()); step = gcd(abs(dvec[0]), abs(dvec[1])) or 1
        cs = {}
        for P in on:
            k = (proj[P] - p0) // (dvec[0] ** 2 + dvec[1] ** 2)
            cs[k] = d[P] % L
        assert all(v for v in cs.values()), 'coefficient divisible by l'
        out[w] = nmod_poly([cs.get(k, 0) for k in range(max(cs) + 1)], L)
    return out

DEC = {key(parse(l.split('#')[0].strip())) for l in open(DFILE) if l.split('#')[0].strip()}
runs = [r for fn in FILES for r in json.load(open(fn))['runs'] if r['target'] == TG]
SETS = []
for r in runs:
    S = []
    for s in r['factors']:
        d = parse(s)
        if key(d) in DEC: continue
        assert all(c % L for c in d.values()), 'a coefficient is divisible by l: choose another prime'
        S.append((s, d))
    SETS.append(S)
if BLOW is not None:
    want = lambda w: w[0] > 0 and w[1] > 0
    title = 'blow-up test at (r, z) = (%d, %d), tangent (z - z0)/(r - r0) = %d/%d' % BLOW
elif INFP is not None:
    want = lambda w: w[0] > 0 and w[1] > 0
    title = 'local test at the point at infinity (u, T) = (0, %d/%d), u = 1/r, T = r^2/z' % INFP
elif INFZ is not None:
    want = lambda w: w[0] > 0 and w[1] > 0
    title = 'local test at (r, z) = (%d/%d, oo) in (x, y) = (r - r0, 1/z)' % INFZ
elif AT is None:
    want = lambda w: min(w) < 0
    title = 'integrality (directions with min(w) < 0)'
else:
    want = lambda w: w[0] > 0 and w[1] > 0
    title = 'local test at (r, z) = %s (directions with w > 0)' % (AT,)
RAYS = []; AXX = []; AXY = []
for S in SETS:
    Rs = {}; axx = axy = False
    for s, d in S:
        if BLOW is not None:
            if shift(d, BLOW[0], BLOW[1]).get((0, 0), 0) != 0: continue   # f(q) != 0 exactly: no branch through q
            d = blowup(d, *BLOW)
            if (0, 0) in d and d[(0, 0)] % L: continue
            assert all(c % L for c in d.values()), 'transformed coefficient divisible by l'
        if INFP is not None:
            d = infpar(d, *INFP)
            if (0, 0) in d and d[(0, 0)] % L: continue
            assert all(c % L for c in d.values()), 'transformed coefficient divisible by l'
        if INFZ is not None:
            d = infz(d, *INFZ)
            if (0, 0) in d and d[(0, 0)] % L: continue
            assert all(c % L for c in d.values()), 'transformed coefficient divisible by l'
        if AT is not None:
            d = shift(d, *AT)
            if (0, 0) in d and d[(0, 0)] % L: continue   # f(q) != 0 mod l: f has no point reducing to q
            assert all(c % L for c in d.values()), 'translated coefficient divisible by l'
        if AT is not None or INFZ is not None or INFP is not None or BLOW is not None:
            if all(k[0] >= 1 for k in d): axx = True
            if all(k[1] >= 1 for k in d): axy = True
        for w, E in rays(d).items():
            if want(w): Rs.setdefault(w, []).append((s, E))
    RAYS.append(Rs); AXX.append(axx); AXY.append(axy)
common = set(RAYS[0])
for Rs in RAYS[1:]: common &= set(Rs)
print('%s mod %d, %s: %d orders; directions present in every order: %d' % (TG, L, title, len(SETS), len(common)), flush=True)
bad = []
for w in sorted(common):
    G = None
    for Rs in RAYS:
        Q = nmod_poly([1], L)
        for s, E in Rs[w]: Q = Q * E
        G = Q if G is None else G.gcd(Q)
        if G.degree() == 0: break
    if G.degree() > 0:
        bad.append((w, G))
        print('  w = %s: common edge roots, gcd degree %d: %s' % (w, G.degree(), str(G)[:120]), flush=True)
        from fractions import Fraction
        def rr(a, m=L):
            r0, r1 = m, a % m; s0, s1 = 0, 1
            while r1 * r1 * 2 > m:
                q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
            return Fraction(r1, s1)
        fl = G.factor()[1]
        print('     roots t (rational reconstruction of the linear factors, with multiplicity): %s; non-linear factors: %d' % (
            [(str(rr(-int(f[0]))), e) for f, e in fl if f.degree() == 1], sum(1 for f, e in fl if f.degree() > 1)), flush=True)
        for i, Rs in enumerate(RAYS):
            hits = [s[:70] for s, E in Rs[w] if E.gcd(G).degree() > 0]
            print('     order #%d: %s' % (i, hits[:4]), flush=True)
axis = [n for n, A in (('x', AXX), ('y', AXY)) if A and all(A)]
if AT is not None or INFZ is not None or INFP is not None or BLOW is not None:
    print('  axis factors (divisible by x / by y) per order: %s / %s; axis flags: %s' % (
        sum(AXX), sum(AXY), axis or 'none'), flush=True)
ok = not bad and not axis
print('%s: %d directions with a common edge root%s%s' % (TG, len(bad), '; AXIS ' + str(axis) if axis else '',
      ' -> certificate holds' if ok else ''), flush=True)
