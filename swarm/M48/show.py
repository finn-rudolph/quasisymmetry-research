"""M48: print the smallest equations of a stored core with small rational coefficients reconstructed. usage: show.py <tag> [n] [maxterms]"""
import pickle, sys
from fractions import Fraction
from qslib import exact
tag = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 6; cap = int(sys.argv[3]) if len(sys.argv) > 3 else 60
D = pickle.load(open('swarm/M48/cache/%s.out' % tag, 'rb'))
p, order = D['p'], D['order']
def rr(c):
    for den in range(1, 2000):
        num = c * den % p
        if num > p // 2: num -= p
        if abs(num) < 5000: return Fraction(num, den)
    return None
polys = sorted(D['polys'], key=len)
for d in polys[:n]:
    if len(d) > cap: break
    # normalise: scale so that coefficients are small rationals
    items = sorted(d.items(), key=lambda mc: (-sum(mc[0]), mc[0]))
    best = None
    for m0, c0 in items[:3]:
        inv = pow(c0, -1, p)
        cs = [rr(c * inv % p) for m, c in items]
        if all(x is not None for x in cs):
            best = cs; break
    if best is None:
        print(len(d), 'terms: no small rational form'); continue
    from math import lcm
    L = 1
    for x in best: L = lcm(L, x.denominator)
    out = []
    for (m, c), x in zip(items, best):
        mon = '*'.join('%s%s' % (v, '^%d' % e if e > 1 else '') for v, e in zip(order, m) if e) or '1'
        out.append('%+d %s' % (x * L, mon))
    print(len(d), 'terms:', ' '.join(out)); print()
