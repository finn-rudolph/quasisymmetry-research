"""M141 late referee: the T-varying quartic class: 4 nu^2 k0^2 = -1 and
P1 = 4 T0^2 + (4 nu k0^2 - 2 nu / k0^2) T0 + nu^2 (k0^4 - 1)  (mod p).  Usage: tvar_p1.py file.json [...]"""
import json
import sys
for f in sys.argv[1:]:
    d = json.load(open(f)); p = d['p']; S = d['survivors']
    inv = lambda a: pow(a % p, -1, p)
    ok = 0
    for x in S:
        k0, nu, T0 = x['k0'], x['nu'], x['T0']
        q = (4 * nu * nu * k0 * k0 + 1) % p == 0
        P1 = (4 * T0 * T0 + (4 * nu * k0 * k0 - 2 * nu * inv(k0 * k0)) * T0 + nu * nu * (k0 ** 4 - 1)) % p
        ok += q and P1 == x['P1']
    print('%s (p = %d): %d of %d points on the quartic with this P1' % (f, p, ok, len(S)))
