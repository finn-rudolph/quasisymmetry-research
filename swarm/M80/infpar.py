# Last updated 2026-11-23 11:35 by M80 (Claude Opus 5.5)
"""Local test at the points at infinity of direction w = (-1, -2) (v(r) = -k, v(z) = -2k: h0 -> 0 with g0^2 = r^2/z
finite), the second direction left by tropint.py's integrality test.
Toric chart (u, T) = (1/r, r^2/z) (a torus automorphism; v(u) > 0, v(T) = 0 there). A factor f = sum c_ab r^a z^b
becomes g_f(u, T) = sum c_ab u^(N - a - 2b) T^(M - b) (N = max(a + 2b), M = max b); E_f(T) = g_f(0, T) (exact).
Phi = gcd over the orders s of prod_{f in S_s} E_f (exact over Z, powers of T removed): the T-values at which EVERY
order has a factor through (u, T) = (0, T) over Q-bar. Prints Phi, its factors and its rational roots T0;
the local test at each point (u, T) = (0, T0) is `tropint.py ... --infpar T0`.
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
roots = []
for f, e in Phi.factor()[1]:
    if f.degree() == 1: roots.append('%d/%d' % (-int(f.coeffs()[0]), int(f.coeffs()[1])))
    else: print('  ** irrational factor %s: needs a local test over its field' % f, flush=True)
print('%s: rational roots T of Phi (points (u, T) = (0, T) at infinity of direction (-1, -2)): %s' % (TG, ' '.join(roots)), flush=True)
