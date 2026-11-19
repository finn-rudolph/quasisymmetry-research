import json, sys
from flint import fmpq_mpoly_ctx, fmpq
E = json.load(open(sys.argv[1]))
names = E['names']; act = E['active']
unk = [n for n in act if n not in ('h', 's')]
ctx = fmpq_mpoly_ctx.get(['h', 's'] + unk, 'lex')
def P(d):
    out = {}
    for e, c in d.items():
        e = list(map(int, e.split(',')))
        out[tuple(e[names.index(n)] for n in ['h', 's'] + unk)] = fmpq(*map(int, (c + '/1').split('/')[:2])) if '/' in c else fmpq(int(c))
    return ctx.from_dict(out)
for which in sys.argv[2].split(','):
    f = P(E['gM']) if which == 'gM' else P(E['equations'][int(which)])
    # group by unknown monomial
    grp = {}
    for m, c in f.to_dict().items():
        grp.setdefault(m[2:], {})[m[:2]] = c
    print('==', which, 'unknown-monomials', len(grp))
    for k in sorted(grp, key=lambda k: (sum(k), k)):
        ctx2 = fmpq_mpoly_ctx.get(['h', 's'], 'lex')
        q = ctx2.from_dict(grp[k])
        fac = q.factor()
        print('  ', '*'.join('%s^%d' % (n, a) for n, a in zip(unk, k) if a) or '1', ':', str(fac)[:160])
