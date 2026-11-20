# Last updated 2026-11-19 19:40 by M55 (Claude Opus 5.5)
"""theorem.md Part A, steps 1-2 (exact, sympy over Q), on the export over Q[h]:
(1) every raw pivot / removed content (key raw_guards) is a non-zero rational times a power of h; guard list = [h];
(2) gM and the five targets ay, az, s1, uy3, uz3 equal the formulas written in theorem.md A2;
(3) the five targets vanish when k3v1 = k3v3 = k4v2 = k4v4 = 0.
usage: targets_m1.py [EXPORT.json.xz]   (default swarm/M55/runs/m1q_L10.json.xz)"""
import sys, json, lzma
from fractions import Fraction
import sympy as sp

f = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M55/runs/m1q_L10.json.xz'
E = json.loads(lzma.open(f).read())
X = sp.symbols(E['names'])
V = dict(zip(E['names'], X))


def poly(terms):
    return sp.expand(sum(sp.Rational(Fraction(c).numerator, Fraction(c).denominator) *
                         sp.Mul(*[x ** int(e) for x, e in zip(X, k.split(','))]) for k, c in terms.items()))


# (1)
ih = E['names'].index('h')
okg = E['guards'] == ['h'] and all(
    len(g) == 1 and all(int(e) == 0 for i, e in enumerate(k.split(',')) if i != ih) and Fraction(c) != 0
    for g in E['raw_guards'] for k, c in g.items())
print('(1) %d raw pivots/contents, each const * h^k: %s; guard list %s' % (len(E['raw_guards']), okg, E['guards']))
# (2), (3)
h, k3v0, k3v1, k3v3, k4v2, k4v4 = (V[n] for n in ['h', 'k3v0', 'k3v1', 'k3v3', 'k4v2', 'k4v4'])
R = sp.Rational
ay = 8 * k3v3 - 64 * k3v3 ** 2 - 64 * h ** 2 * k3v3
written = dict(gM=64 * h ** 4 + 256 * h ** 2 * k3v3 + 192 * h * k3v0 + 128 * k3v3 ** 2 - 16 * k3v3,
               ay=ay, az=2 * k3v3, s1=ay - 32 * h * k3v1, uy3=k4v2,
               uz3=-R(2, 3) * h ** 2 * k3v3 - h * k3v1 - R(2, 3) * k3v3 ** 2 + k3v3 / 12 - k4v4 / 3)
zero = {k3v1: 0, k3v3: 0, k4v2: 0, k4v4: 0}
ok = okg
for name, w in written.items():
    e = poly(E['gM'] if name == 'gM' else E['targets'][name])
    same = sp.expand(e - w) == 0
    van = True if name == 'gM' else sp.expand(e.subs(zero)) == 0
    print('(2) %-3s = formula of theorem.md A2: %s%s' % (name, same, '' if name == 'gM' else
                                                       ';  (3) zero when k3v1 = k3v3 = k4v2 = k4v4 = 0: %s' % van))
    ok = ok and same and van
print('RESULT: %s' % ('theorem.md A1 (guards) and A2 (gM, targets) CONFIRMED on the export' if ok else 'FAILED'))
