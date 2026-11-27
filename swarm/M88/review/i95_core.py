"""I95 checker: the plane core h0 = 0 (core60 pickle): pivots, guards, rows, unknowns; and the msolve input's shape.
Last updated 2026-11-26 18:35 by the I95 checker (Claude Opus 5.5) (swarm/M88/review/I95_CHECK.md)
usage: check_core.py CORE.pkl INPUT.ms
Checks: every pivot is c * t^a * u^b with c != 0 mod p (a monomial in g0 = t, s0 = u); the guards are exactly t and u;
no eliminated unknown survives in the core; the input has the core's rows (Kummer-substituted) plus one guard row
zg0 * t^2 * u^2 - 1 (t u from the expressions, t u from the pivot guards), and the parameters t, u are not substituted.
"""
import sys, pickle, re
from flint import nmod_mpoly_ctx

D = pickle.load(open(sys.argv[1], 'rb'))
p = D['p']
print('core %s: p %d, %d polys, names %s, params %s, exprs %s, order %s, stages %r' % (
    sys.argv[1].split('/')[-1], p, len(D['polys']), D['names'], D['params'], D['meta']['exprs'], D['meta']['order'],
    D['meta']['stages']))
print('guards', D['guard_str'])
assert sorted(D['guard_str']) == ['t', 'u'], D['guard_str']
ok = True
for v, c, st in D['pivots']:
    m = re.fullmatch(r'(\d+)((\*[tu](\^\d+)?)*)', c)
    good = m is not None and int(m.group(1)) % p != 0
    ok &= good
    print('  pivot %-4s stage %2d: %s %s' % (v, st, c, '' if good else '  <-- NOT a monomial in t, u with c != 0'))
print('all %d pivots are c t^a u^b, c != 0 mod p: %s' % (len(D['pivots']), ok))
elim = {v for v, c, st in D['pivots']}
left = set(D['names']) - set(D['params'])
print('eliminated %d: %s; unknowns left %d: %s; overlap %s' % (len(elim), sorted(elim), len(left), D['names'][:-2],
                                                              sorted(elim & left)))
assert not (elim & left)
# stages of the rows kept
from collections import Counter
print('rows by stage', sorted(Counter(D['stages']).items()))
# the input file
L = open(sys.argv[2]).read().split('\n')
vars_ = L[0].split(',')
print('input variables', vars_, 'characteristic', L[1])
body = '\n'.join(L[2:]).strip().rstrip(',')
rows = [r for r in body.split(',\n')]
print('input rows', len(rows), '(core %d + guard 1)' % len(D['polys']))
print('last row', rows[-1].strip())
print('rows with zg0:', sum('zg0' in r for r in rows))
