# Last updated 2026-11-23 18:29 by M83 (Claude Fable 5.2)
"""M83: factor the w-top forms (and optionally lower pieces) of the chart-N rows on a line, t symbolic, mod p.
usage: topfactor.py SYS.json P w_a2v,..,w_zt [piece=0]"""
import sys, json
from collections import defaultdict
from flint import nmod_mpoly_ctx, Ordering
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]
piece = int(sys.argv[4]) if len(sys.argv) > 4 else 0
names = ['t'] + S['vars']
ctx = nmod_mpoly_ctx.get(names, P, Ordering.degrevlex)
def pieces(terms):
    d = defaultdict(dict)
    for k, e, c in terms:
        wd = sum(a * b for a, b in zip(w, e))
        key = (int(k),) + tuple(e)
        d[wd][key] = (d[wd].get(key, 0) + int(c)) % P
    return {wd: ctx.from_dict({k: v for k, v in dd.items() if v}) for wd, dd in d.items()}
seen = {}
for p_ in S['polys']:
    pc = pieces(p_['terms']); ds = sorted([x for x in pc if not pc[x].is_zero()], reverse=True)
    f = pc[ds[piece]]
    c, fac = f.factor()
    desc = []
    for g, m in fac:
        s = str(g)
        if len(s) > 300: s = '<%d terms, degs %s>' % (len(g), list(g.degrees()))
        desc.append('(%s)^%d' % (s, m))
    print(p_['label'], 'D=%d' % ds[piece], ' * '.join(desc))
