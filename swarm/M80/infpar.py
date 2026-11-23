# Last updated 2026-11-23 11:27 by M80 (Claude Opus 5.5)
"""Local test at the points at infinity of direction w = (-1, -2) (v(r) = -k, v(z) = -2k: h0 -> 0 with g0^2 = r^2/z
finite), the second direction left by tropint.py's integrality test.
Toric chart (u, T) = (1/r, r^2/z) (a torus automorphism; v(u) > 0, v(T) = 0 there). A factor f = sum c_ab r^a z^b
becomes g_f(u, T) = sum c_ab u^(N - a - 2b) T^(M - b) (N = max(a + 2b), M = max b); E_f(T) = g_f(0, T) (exact).
Phi = gcd over the orders s of prod_{f in S_s} E_f (exact over Z, powers of T removed): the T-values at which EVERY
order has a factor through (u, T) = (0, T) over Q-bar. For each root t of Phi mod l (Phi squarefree mod l, so t lifts
to a unique root tau of Phi), and each order: the factors through (0, t) mod l must pass through (0, tau) exactly
(gcd(E_f, Phi)(t) = 0, else flagged) and be smooth there with both linear coefficients units: c10 = coefficient of
u in g_f(u, t), c01 = E_f'(t). Then a point p of F' reducing to (0, t) has v(u_p) = v(T_p - tau) and
ac(T_p - tau)/ac(u_p) = -c10/c01 for the factor of each order through p (ultrametric argument; terms of order >= 2
are strictly smaller). If the sets of slopes of the orders have empty intersection, no point of F' reduces there.
usage: infpar.py U1|U2|U3 l decided_file json_files..."""
import sys, json, re
from flint import fmpz_poly, nmod_poly, fmpz_mod_poly_ctx, fq_default_ctx

TG = sys.argv[1]; L = int(sys.argv[2]); DFILE = sys.argv[3]; FILES = sys.argv[4:]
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
def key(d): return min(tuple(sorted(d.items())), tuple(sorted((k, -v) for k, v in d.items())))
DEC = {key(parse(l.split('#')[0].strip())) for l in open(DFILE) if l.split('#')[0].strip()}
runs = [r for fn in FILES for r in json.load(open(fn))['runs'] if r['target'] == TG]
SETS = []
for r in runs:
    S = []
    for s in r['factors']:
        d = parse(s)
        if key(d) in DEC: continue
        N = max(a + 2 * b for a, b in d); M = max(b for a, b in d)
        E = [0] * (M + 1); lin = [0] * (M + 1)
        for (a, b), c in d.items():
            if a + 2 * b == N: E[M - b] += c
            if a + 2 * b == N - 1: lin[M - b] += c
        S.append((s, fmpz_poly(E), fmpz_poly(lin)))
    SETS.append(S)
def strip_t(p):
    cs = p.coeffs(); i = 0
    while i < len(cs) and cs[i] == 0: i += 1
    return fmpz_poly(cs[i:])
Phi = None
for S in SETS:
    Q = fmpz_poly([1])
    for s, E, lin in S:
        if E.degree() >= 1: Q = Q * strip_t(E)
    Phi = Q if Phi is None else Phi.gcd(Q)
Phi = strip_t(Phi)
print('%s: Phi = gcd over %d orders of prod E_f (exact over Z): degree %d; factors over Q: %s' % (
    TG, len(SETS), Phi.degree(), [(str(f), e) for f, e in Phi.factor()[1]]), flush=True)
MP = fmpz_mod_poly_ctx(L)
Phim = nmod_poly([int(c) % L for c in Phi.coeffs()], L)
assert Phim.degree() == Phi.degree() and Phim.gcd(Phim.derivative()).degree() == 0, 'Phi not squarefree of full degree mod l'
flags = 0
for phj, mult in Phim.factor()[1]:
    k = phj.degree()
    Fq = fq_default_ctx(modulus=MP([int(x) for x in phj.coeffs()]), var='t', fq_type='FQ_NMOD'); t = Fq.gen()
    def ev(p):
        v = Fq(0); tp = Fq(1)
        for c in p.coeffs(): v = v + Fq(int(c) % L) * tp; tp = tp * t
        return v
    slopes = []
    for i, S in enumerate(SETS):
        sl = set(); bad = []
        for s, E, lin in S:
            if E.degree() < 1 or not ev(E).is_zero(): continue
            if not ev(E.gcd(Phi)).is_zero(): bad.append(('accidental', s[:60])); continue
            c10 = ev(lin); c01 = ev(E.derivative())
            if c10.is_zero() or c01.is_zero(): bad.append(('singular/axis', s[:60])); continue
            sl.add(str(-c10 / c01))
        slopes.append(sl)
        if bad: flags += 1; print('   ** root of %s, order #%d: %s' % (str(phj)[:40], i, bad), flush=True)
    inter = set.intersection(*slopes)
    print('  root of %s (degree %d): slopes per order %s; common slopes: %d' % (
        str(phj)[:50], k, [len(x) for x in slopes], len(inter)), flush=True)
    flags += len(inter) > 0
print('%s: %s' % (TG, 'no point of F\' reduces to a point at infinity of direction (-1,-2)' if not flags else 'FLAGS: %d' % flags), flush=True)
