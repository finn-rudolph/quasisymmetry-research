"""M141 late referee: in the T-varying leftovers, is P1 a quadratic in T0 for each (k0, nu)?  Fit and test, mod p."""
import json, sys
from itertools import product
f, = sys.argv[1:]
d = json.load(open(f)); p = d['p']; S = d['survivors']
inv = lambda a: pow(a % p, -1, p)
pairs = sorted({(x['k0'], x['nu']) for x in S})
for k0, nu in pairs:
    pts = sorted({(x['T0'], x['P1']) for x in S if (x['k0'], x['nu']) == (k0, nu)})
    sols = [(a, b, c) for a, b, c in product(range(p), repeat=3) if all((a * t * t + b * t + c - q) % p == 0 for t, q in pts)]
    i = 2 * nu * k0 % p
    # normalised: a k0^2 ..., print a, b, c and b/a, c/a, a*k0^m
    out = []
    for a, b, c in sols:
        out.append('a=%d b=%d c=%d | a*k0^2=%d b=%d c/k0^2=%d | b/(a nu k0^2)=%s c/(a nu^2 k0^4)=%s' % (
            a, b, c, a * k0 * k0 % p, b, c * inv(k0 * k0) % p,
            (b * inv(a * nu * k0 * k0) % p) if a else '-', (c * inv(a * nu * nu * k0 ** 4) % p) if a else '-'))
    print('k0 %2d nu %2d (i = 2 nu k0 = %2d): %d distinct T0; fits: %s' % (k0, nu, i, len(pts), out))
