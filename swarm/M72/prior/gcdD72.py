# M72 prior-art copy of swarm/X38/prior/gcdD.py (unchanged apart from this line)
# Last updated 2026-11-21 08:41 by the brief writer of X38 (Claude Opus 5.5)
"""gcd mod P of two certificate denominators D(t) written by padedeg.py --save (same line, same prime, two column
orders): its degree, its factorisation (degree, multiplicity), and the F_P-roots, compared with the guard roots.
usage: gcdD.py D1.txt D2.txt [line "a0,a1;b0,b1;c0,c1"]"""
import sys
from flint import nmod_poly


def load(fn):
    a, b = open(fn).read().split('\n')[:2]
    P = int(a.split()[1])
    return P, nmod_poly([int(x) for x in b.split()], P)


P1, D1 = load(sys.argv[1])
P2, D2 = load(sys.argv[2])
assert P1 == P2
P = P1
G = D1.gcd(D2)
print('deg D1 %d, deg D2 %d, deg gcd %d' % (D1.degree(), D2.degree(), G.degree()))
if G.degree() > 0:
    c, fac = G.factor()
    print('gcd factors (deg, mult):', sorted((g.degree(), e) for g, e in fac))
    roots = sorted(int(-g.coeffs()[0]) % P for g, e in fac if g.degree() == 1)
    print('F_P roots of gcd:', roots)
    if len(sys.argv) > 3:
        lin = [tuple(int(x) for x in s.split(',')) for s in sys.argv[3].split(';')]
        for r in roots:
            vals = [(u0 + u1 * r) % P for (u0, u1) in lin]
            show = []
            for v in vals:                                  # small rational reconstruction for display
                for q in range(1, 50):
                    num = v * q % P
                    num = num if num < P // 2 else num - P
                    if abs(num) < 10000:
                        show.append('%d/%d' % (num, q) if q > 1 else str(num))
                        break
                else:
                    show.append('?')
            print('  root t = %d: (h0, g0, s0) = (%s)' % (r, ', '.join(show)))
