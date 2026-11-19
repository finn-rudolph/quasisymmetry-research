"""prior M43, test F: is the stage-<=9 part of the L=10 export (referee's line core, pass 9) the L=9 symbolic core
restricted to the line p0 + t(2,3,5)?  Exact (flint)."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'm42'))
from m42lib import *
from flint import fmpq_mpoly_ctx, Ordering, fmpq
names = ['t'] + X
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
T = ctx.gens()[0]
line = (1 + 2 * T, -2 + 3 * T, fmpq(3, 2) + 5 * T)
sym = load_sym()
def restrict(q):
    acc = ctx.from_dict({})
    for e, cp in q.items():
        c = ctx.from_dict({})
        for (a, b, cc), v in cp.items():
            c += fmpq(v.numerator, v.denominator) * line[0] ** a * line[1] ** b * line[2] ** cc
        acc += c * ctx.from_dict({tuple([0] + list(e)): 1})
    return acc
d = json.load(open(sys.argv[1]))
nm = d['names']; ix = [nm.index(n) for n in ['h0'] + X]
L = []
for P in d['stage9']['polys']:
    L.append(ctx.from_dict({tuple(m[i] for i in ix): fmpq(*map(int, c.split('/'))) if '/' in c else fmpq(int(c)) for m, c in P}))
S = [restrict(q) for q in sym]
for i, s in enumerate(S):
    hits = []
    for j, l in enumerate(L):
        q, r = divmod(s, l)
        if r.is_zero() and q.is_constant():
            hits.append(j)
    print('sym core poly', i, '(terms on line %d)' % len(s), '-> proportional to line pass-9 poly', hits)
