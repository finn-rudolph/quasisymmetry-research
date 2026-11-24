# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee: exact rows (chart72Q.py) reduced mod P against the generator's rows mod P (chart72.py), term by term;
also the x-supports (monomials in the jets with any t-power) over Q and mod P."""
import json, sys
from fractions import Fraction
E = json.load(open(sys.argv[1]))
for path in sys.argv[2:]:
    S = json.load(open(path)); P = int(S['source']['p']); diff = 0; xs = 0; nt = 0
    assert [p['label'] for p in S['polys']] == [p['label'] for p in E['polys']]
    for pe, ps in zip(E['polys'], S['polys']):
        a = {}
        for k, e, c in pe['terms']:
            c = Fraction(c); assert c.denominator % P; v = c.numerator * pow(c.denominator, -1, P) % P
            if v: a[(k, tuple(e))] = v
        b = {(k, tuple(e)): int(c) % P for k, e, c in ps['terms'] if int(c) % P}
        nt += len(b); diff += len(set(a) ^ set(b)) + sum(a[x] != b[x] for x in set(a) & set(b))
        xq = {tuple(e) for k, e, c in pe['terms']}; xp = {e for (k, e) in b}; xs += len(xq ^ xp)
    print('P = %d: generator terms %d, differences from the reduced exact rows %d; x-supports differing %d' % (P, nt, diff, xs))
