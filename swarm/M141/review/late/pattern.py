"""M141 late referee: patterns of the census leftovers. Usage: pattern.py file.json [file.json ...]"""
import json, sys
from collections import Counter
for f in sys.argv[1:]:
    d = json.load(open(f)); p = d['p']; S = d['survivors']
    m = (-pow(4, -1, p)) % p
    on = [x for x in S if x['nu'] ** 2 * x['k0'] ** 2 % p == m]
    print('== %s  p = %d: %d points; on 4 nu^2 k0^2 = -1: %d' % (f, p, len(S), len(on)))
    off = [x for x in S if x not in on]
    print('   off: nu^2 k0^2 values', Counter(x['nu'] ** 2 * x['k0'] ** 2 % p for x in off).most_common(6))
    print('   k0 values (on):', sorted(Counter(x['k0'] for x in on).items()))
    print('   k0^4 of k0 values (on):', sorted(set(pow(x['k0'], 4, p) for x in on)), ' -1 =', p - 1)
    print('   (P1, P3, P5) (on):', Counter((x['P1'], x['P3'], x['P5']) for x in on).most_common(6))
    print('   2 nu k0 values (on):', Counter(2 * x['nu'] * x['k0'] % p for x in on))
    print('   I2 per (k0, nu) (on):', Counter(len({x['I2'] for x in on if (x['k0'], x['nu']) == kn})
                                       for kn in {(x['k0'], x['nu']) for x in on}))
    print('   points per (k0, nu) (on):', Counter(Counter((x['k0'], x['nu']) for x in on).values()))
