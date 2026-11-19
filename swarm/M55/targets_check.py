# Last updated 2026-11-19 09:15 by M53
"""(1) Exact: each target of (AX0_2)(ii) (export of ax0_q.py over Q) vanishes when the six coordinates
k3v1 k3v3 k4v2 k4v4 k5v1 k6v2 are set to 0, i.e. lies in their ideal in Q[h, unknowns].
(2) Consistency: the exact export reduced mod p equals the mod-p export of M34's exporter (ax0_par53.py, same code
path as the cluster job AX0M2) as sets of polynomials up to non-zero scalars.
usage: targets_check.py EXPORT.json.xz MODP.ms"""
import sys, json, lzma, re
from fractions import Fraction
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, fmpq, Ordering
E = json.loads(lzma.open(sys.argv[1]).read())
names = E['names']
SIX = ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2']
TARGETS = ['ay', 'az', 's1', 's2', 's3', 'uy3', 'uy4', 'uy5', 'uz3', 'uz4', 'uz5']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
def poly(terms):
    return ctx.from_dict({tuple(int(x) for x in e.split(',')): fmpq(Fraction(c).numerator, Fraction(c).denominator)
                          for e, c in terms.items()})
zero = {names.index(n): 0 for n in SIX}
ok = True
for t in TARGETS:
    f = poly(E['targets'][t])
    g = f.subs(zero)
    print('target %-4s: %5d terms, total degree %2d, with the six coordinates = 0: %s' % (
        t, len(f), f.total_degree(), 'ZERO' if g.is_zero() else 'NONZERO (%d terms)' % len(g)))
    ok &= g.is_zero()
print('RESULT (1): every target lies in the ideal of the six coordinates' if ok else 'RESULT (1): FAILED')
# (2)
P = 65521
L = open(sys.argv[2]).read().split('\n')
vs = L[0].strip().split(',')
assert int(L[1]) == P
rows = '\n'.join(L[2:]).strip().rstrip(',').split(',\n')
mctx = nmod_mpoly_ctx.get(vs, P, Ordering.degrevlex)
def parse_ms(s):
    d = {}
    for term in s.replace('\n', '').split('+'):
        parts = term.split('*')
        c = int(parts[0]) if re.fullmatch(r'\d+', parts[0]) else 1
        mons = parts[1:] if re.fullmatch(r'\d+', parts[0]) else parts
        e = [0] * len(vs)
        for m in mons:
            v, _, k = m.partition('^')
            e[vs.index(v)] += int(k) if k else 1
        d[tuple(e)] = (d.get(tuple(e), 0) + c) % P
    return mctx.from_dict({k: v for k, v in d.items() if v})
modp = [parse_ms(r) for r in rows if not r.startswith('T')][:len(E['equations'])]
def to_modp(terms):
    d = {}
    for e, c in terms.items():
        e = [int(x) for x in e.split(',')]
        ee = [0] * len(vs)
        for j, n in enumerate(names):
            if e[j]:
                ee[vs.index(n)] = e[j]
        c = Fraction(c)
        d[tuple(ee)] = (d.get(tuple(ee), 0) + c.numerator * pow(c.denominator, -1, P)) % P
    return mctx.from_dict({k: v for k, v in d.items() if v})
def monic(f):
    return f * pow(int(f.leading_coefficient()), -1, P)
A = sorted(str(monic(to_modp(t))) for t in E['equations'])
B = sorted(str(monic(f)) for f in modp)
print('RESULT (2): exact export mod %d %s the mod-p export (%d and %d equations)' % (P, 'EQUALS' if A == B else 'DIFFERS FROM', len(A), len(B)))
