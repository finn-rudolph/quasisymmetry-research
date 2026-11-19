"""M43: the (sigma, a, b) weight-(2,1,1) directions at O*: initial forms psi_3^(4), psi_2^(5), psi_1^(5); the hidden
syzygy psi_1^(5) = l * psi_3^(4) (l linear); psi_1' = psi_1 - l psi_3 and its weight-6 part at the common zeros of
psi_2^(5), psi_3^(4) (sigma = 1).  Exact at rational p.  usage: dir211.py h,g,s [T=8]"""
import sys, os, time
from fractions import Fraction
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ostar import local
sg, a, b = sp.symbols('sigma a b')


def wpart(d, w):
    return sp.Add(*[sp.Rational(c.numerator, c.denominator) * sg**k * a**l * b**m for (k, l, m), c in d.items() if 2 * k + l + m == w])


def full(d, wmax):
    return sp.Add(*[sp.Rational(c.numerator, c.denominator) * sg**k * a**l * b**m for (k, l, m), c in d.items() if 2 * k + l + m <= wmax])


pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
T = int(sys.argv[2]) if len(sys.argv) > 2 else 8
t0 = time.time()
psi = local(pt, T)['psi']
lows = [min(2 * k + l + m for (k, l, m) in d) for d in psi]
p3_4 = sp.expand(wpart(psi[2], 4)); p2_5 = sp.expand(wpart(psi[1], 5)); p1_5 = sp.expand(wpart(psi[0], 5))
q, r = sp.div(p1_5, p3_4, a, b, sg)
print('p', [str(v) for v in pt], 'lowest (2,1,1)-weights of psi_1..3:', lows, ' psi_1^(5) = l psi_3^(4) + r with l =', q, ', r == 0:', sp.expand(r) == 0)
l = q
psi1p = sp.expand(full(psi[0], 7) - l * full(psi[2], 6))
w6 = sp.expand(sum(t for t in sp.Add.make_args(psi1p) if sp.Poly(t, sg, a, b).monoms()[0][0] * 2 + sum(sp.Poly(t, sg, a, b).monoms()[0][1:]) == 6))
low1p = min(2 * m[0] + m[1] + m[2] for m in sp.Poly(psi1p, sg, a, b).monoms())
print("   psi_1' lowest weight:", low1p)
G = sp.groebner([p3_4.subs(sg, 1), p2_5.subs(sg, 1)], a, b, order='lex')
print('   common zeros of psi_3^(4), psi_2^(5) at sigma = 1: GB', [sp.factor(x) for x in G.exprs])
G3 = sp.groebner([p3_4.subs(sg, 1), p2_5.subs(sg, 1), w6.subs(sg, 1)], a, b, order='lex')
print("   adding psi_1'^(6): GB", [sp.factor(x) for x in G3.exprs], ' %.1fs' % (time.time() - t0))
