# Last updated 2026-11-24 11:20 by the referee of M83 (Claude Opus 5.5)
"""Referee of M83: (H0) on the plane. The exact plane chart-N file of work/chart72Q.py (msolve format, characteristic 0)
against the generator's plane files mod p (swarm/M72/prior/chart72.py), term by term; prime factors of the
denominators. Own parser. usage: h0plane.py PLANE_Q.ms PLANE_P1.ms P1 [PLANE_P2.ms P2 ...]"""
import sys, re
from fractions import Fraction
def parse(path):
    L = open(path).read().split('\n'); V = L[0].split(','); body = ''.join(L[2:]).replace(' ', '').replace('\n', '')
    out = []
    for p in [p for p in body.split(',') if p]:
        d = {}
        for t in re.findall(r'[+-]?[^+-]+', p):
            sg = -1 if t.startswith('-') else 1; t = t.lstrip('+-'); c = Fraction(1); e = dict.fromkeys(V, 0)
            for f in t.split('*'):
                if re.fullmatch(r'[0-9]+(/[0-9]+)?', f): c *= Fraction(f)
                else:
                    n, _, a = f.partition('^'); e[n] += int(a) if a else 1
            k = tuple(e[v] for v in V); d[k] = d.get(k, 0) + sg * c
        out.append({k: v for k, v in d.items() if v})
    return V, out
VQ, Q = parse(sys.argv[1])
den = 1
from math import lcm
for r in Q:
    for c in r.values(): den = lcm(den, c.denominator)
fs = []; n = den; i = 2
while i * i <= n and i < 10**6:
    if n % i == 0:
        fs.append(i)
        while n % i == 0: n //= i
    i += 1
if n > 1: fs.append(n)
print('exact plane rows: %d polynomials (with the inverse row), %d terms; prime factors of the denominators: %s' % (len(Q), sum(map(len, Q)), fs))
for path, P in zip(sys.argv[2::2], sys.argv[3::2]):
    P = int(P); VP, R = parse(path); assert VP == VQ and len(R) == len(Q)
    diff = 0; xs = 0
    for a, b in zip(Q, R):
        ar = {k: v.numerator * pow(v.denominator, -1, P) % P for k, v in a.items()}; ar = {k: v for k, v in ar.items() if v}
        br = {k: int(v) % P for k, v in b.items()}; br = {k: v for k, v in br.items() if v}
        k0 = next(iter(br)); lam = br[k0] * pow(ar[k0], -1, P) % P     # the files differ by one constant per row (monic mod p, integral over Q)
        diff += len(set(ar) ^ set(br)) + sum(lam * ar[k] % P != br[k] for k in set(ar) & set(br))
        xs += len({k[2:] for k in a} ^ {k[2:] for k in br})          # supports in the jets (and zt), any power of h0, g0
    print('  mod %d: generator %d terms; differences from the reduced exact rows (up to one constant per row): %d; p divides a denominator: %s; jet supports differing: %d' % (P, sum(map(len, R)), diff, den % P == 0, xs))
