# Last updated 2026-11-19 11:38 by M55 (Claude Opus 5.5)
"""Not vacuous (exact): with the u-coordinates set to 0 every equation of the export vanishes identically, so V is the
symmetric family (the chi coordinates free) and the guard gM is a non-zero polynomial there.
usage: nonvacuous.py EXPORT.json[.xz] u1,u2,..."""
import sys, json, lzma
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq, Ordering
E = json.loads(lzma.open(sys.argv[1]).read() if sys.argv[1].endswith('.xz') else open(sys.argv[1]).read())
names = E['names']
U = sys.argv[2].split(',')
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
def P(t):
    return ctx.from_dict({tuple(int(x) for x in e.split(',')): fmpq(Fraction(c).numerator, Fraction(c).denominator) for e, c in t.items()})
sub = {names.index(u): 0 for u in U}
nz = [i for i, e in enumerate(E['equations']) if not P(e).subs(sub).is_zero()]
g = P(E['gM']).subs(sub)
print('equations not vanishing with %s = 0: %s; gM there = %s' % (','.join(U), nz or 'none', g))
