# Last updated 2026-11-23 17:29 by the prior-art checker of M82 (Claude Opus 5.5)
# compare the stage-L rows of the core over Q (core82q.py) reduced
# mod p with the rows of the mod-p core (core_modp82.py), row by row by label: equal up to a constant and a product of
# guard powers h0^a g0^b (8h0 + g0)^c?  usage: cmpcores82.py COREQ.json COREP.json L
import sys, json
from flint import nmod_mpoly_ctx, Ordering
Q = json.load(open(sys.argv[1])); M = json.load(open(sys.argv[2])); L = int(sys.argv[3]); p = M['p']
assert Q['names'] == M['names']
ctx = nmod_mpoly_ctx.get(Q['names'], p, Ordering.degrevlex)
g = dict(zip(Q['names'], ctx.gens()))
guards = [g['h0'], g['g0'], 8 * g['h0'] + g['g0']]


def conv(terms):
    d = {}
    for m, c in terms:
        a, _, b = c.partition('/')
        d[tuple(m)] = int(a) * pow(int(b) if b else 1, -1, p) % p
    return ctx.from_dict(d)


def strip(f):
    ex = []
    for q in guards:
        e = 0
        while True:
            qq, r = divmod(f, q)
            if not r.is_zero():
                break
            f, e = qq, e + 1
        ex.append(e)
    return f * pow(int(f.leading_coefficient()), -1, p), ex


rq = [conv(t) for t in Q['stage%d' % L]['polys']]
rm = [conv(t) for t in M['stage%d' % L]['polys']]
print('rows: Q %d, mod p %d' % (len(rq), len(rm)))
same = 0
for k, (a, b) in enumerate(zip(rq, rm)):
    (fa, ea), (fb, eb) = strip(a), strip(b)
    if fa == fb:
        same += 1
        if ea != eb:
            print('  c%d: equal up to guard powers (Q %s, mod p %s)' % (k, ea, eb))
    else:
        print('  c%d: DIFFERENT (terms %d / %d)' % (k, len(a), len(b)))
print('equal up to constants and guard powers: %d of %d' % (same, min(len(rq), len(rm))))
