# Referee of X41 (Claude Opus 5.5), 2026-11-23. Independent real-root count of X41's P (degree 806) with Arb
# (python-flint fmpz_poly.complex_roots: certified isolation; real roots are returned with exactly zero imaginary part),
# signs of g(g - 4h) = t (1 - 4 H(t)) at the positive roots, and membership of given approximate real pairs (h, g)
# in the orbit (P(g^2) = 0 and h/g = H(g^2) at a nearby root).
import gzip, json, glob, sys, time
from fractions import Fraction
from flint import fmpz_poly, fmpq_poly, arb, acb, ctx
R = 'swarm/X41/runs/'
t0 = time.time()
P = fmpz_poly([int(c) for c in json.loads(gzip.open(R + 'rur_candidate_P.json.gz').read())['primitive_integer_coefficients']])
def load(name):
    d = json.loads(gzip.open(R + f'rur_smooth_{name}_k1024.json.gz').read())
    if 'serialized_json_parts' in d:
        parts = sorted(glob.glob(R + f'rur_smooth_{name}_k1024_part*.txt.gz'))
        d = json.loads(''.join(gzip.open(p, 'rt').read() for p in parts))
    cs = [Fraction(c['value']) for c in d['coefficient_candidates']]
    return cs
NH = load('NH')
ctx.prec = 4096
roots = P.complex_roots()
print('complex_roots: %d roots in %.1fs' % (len(roots), time.time() - t0), flush=True)
real = [r for r, m in roots if r.imag == 0]
assert all(m == 1 for r, m in roots)
pos = [r.real for r in real if r.real > 0]; neg = [r.real for r in real if r.real < 0]
print('real roots: %d (positive %d, negative %d); zero root: %s' % (len(real), len(pos), len(neg), any(r.real.contains(0) for r in real)))
L = int(P.leading_coefficient())
dP = P.derivative()
def evalq(cs, x):
    acc = arb(0)
    for c in reversed(cs): acc = acc * x + arb(c.numerator) / c.denominator
    return acc
def evalz(poly, x):
    acc = arb(0)
    for c in reversed(poly.coeffs()): acc = acc * x + arb(int(c))
    return acc
ell, non, und = 0, 0, 0
table = []
for t in sorted(pos, key=lambda a: float(a.mid())):
    dp = evalz(dP, t) / L
    H = evalq(NH, t) / dp
    s = 1 - 4 * H
    if s > 0: ell += 1
    elif s < 0: non += 1
    else: und += 1
    g = t.sqrt(); table.append((float(t.mid()), float((H * g).mid()), float(g.mid()), 'ell' if s > 0 else 'non'))
print('positive roots t: 1 - 4H(t) > 0 (elliptic) %d, < 0 %d, undecided %d -> elliptic pairs %d, real pairs %d' % (ell, non, und, 2 * ell, 2 * len(pos)))
for row in table: print('  t=%.12g  h=%.12g  g=%.12g  %s' % row)
# membership of the five sign orbits of real_gamma_points.md (positive-h representatives)
given = [(0.293058478023475729, 1.491789592472409259), (0.734929482286432999, 0.699776231607004824),
         (2.272680223742204833, 1.589995951101844853), (0.863226323983170570, 0.559909051971914632),
         (1.829186194747056612, -0.257147439003049881)]
for h, g in given:
    t = g * g
    best = min(table, key=lambda r: abs(r[0] - t))
    hh = best[1] * (1 if g > 0 else -1)      # h = H g; best stores h for g = +sqrt(t)
    print('given (h,g)=(%.9f,%.9f): nearest root t=%.12g (|dt|=%.1e), predicted h=%.12g (|dh|=%.1e), %s' % (
        h, g, best[0], abs(best[0] - t), hh, abs(hh - h), best[3]))
print('done %.1fs' % (time.time() - t0))
