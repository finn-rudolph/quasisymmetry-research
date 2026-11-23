# Last updated 2026-11-23 17:26 by the prior-art checker of M82 (Claude Opus 5.5)
# gcd mod P of several certificate denominators D(t) on the line
# (h0, g0) = (a + b t, c + d t) (files written by padedeg82.py --save), the roots of the gcd read as points of the line,
# with the ratio g0/h0 shown (artefact lines through the origin, as M72's g0 = 2h0 and g0 = 20h0).
# usage: gcd3_82.py a,b,c,d D1.txt D2.txt [D3.txt ...]
import sys
from flint import nmod_poly


def load(fn):
    a, b = open(fn).read().split('\n')[:2]
    return int(a.split()[1]), nmod_poly([int(x) for x in b.split()], int(a.split()[1]))


a, b, c, d = [int(x) for x in sys.argv[1].split(',')]
Ds = [load(f) for f in sys.argv[2:]]
P = Ds[0][0]
G = Ds[0][1]
for _, D in Ds[1:]:
    G = G.gcd(D)
print('degrees', [D.degree() for _, D in Ds], 'deg gcd', G.degree())


def small(v):
    for q in range(1, 200):
        num = v * q % P
        num = num if num < P // 2 else num - P
        if abs(num) < 100000:
            return '%d/%d' % (num, q) if q > 1 else str(num)
    return '?'


if G.degree() > 0:
    _, fac = G.factor()
    print('gcd factors (deg, mult):', sorted((g.degree(), e) for g, e in fac))
    for g, e in sorted(fac, key=lambda x: x[0].degree()):
        if g.degree() != 1:
            continue
        r = int(-g.coeffs()[0]) % P
        h0, g0 = (a + b * r) % P, (c + d * r) % P
        lab = 'h0 = 0' if h0 == 0 else ('g0 = 0' if g0 == 0 else ('8h0 + g0 = 0' if (8 * h0 + g0) % P == 0 else
              'g0/h0 = ' + small(g0 * pow(h0, -1, P))))
        print('  root t = %d, multiplicity %d: %s' % (r, e, lab))
