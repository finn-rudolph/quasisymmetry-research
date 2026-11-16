"""Which conditions of the slice-level adapted axis system (runs/ax3_L10.pkl) are needed?  Prints, per condition, the
highest-index variables present; exports subsystems for msolve tests."""
import pickle, sys, os
from m27lib import *
from flint import nmod_mpoly_ctx, Ordering
d = pickle.load(open(os.path.join(RUNS, 'ax3_L10.pkl'), 'rb'))
names, p = d['names'], d['p']
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
conds = [(st, ctx.from_dict(c)) for st, c in d['conds']]
def idx(n):
    for pre in ('a', 's', 'nr', 'ni'):
        if n.startswith(pre) and n[len(pre)].isdigit():
            return pre, int(''.join(ch for ch in n[len(pre):] if ch.isdigit()))
    return None, None
info = []
for i, (st, f) in enumerate(conds):
    dg = dict(zip(names, f.degrees()))
    top = {}
    for n in names:
        if dg[n]:
            pre, j = idx(n)
            if pre:
                top[pre] = max(top.get(pre, 0), j)
    info.append((i, st, len(f), f.total_degree(), top))
    print('cond %2d stage %d: %4d terms deg %d; top indices %s' % (i, st, len(f), f.total_degree(), top))
g = dict(zip(names, ctx.gens()))
mode = sys.argv[1] if len(sys.argv) > 1 else ''
if mode:
    # subsets: keep conditions with top n-index <= NN and top s-index <= NS
    NN, NS = [int(v) for v in mode.split(',')]
    sub = [f for (i, st, nt, dgr, top), (st2, f) in zip(info, conds) if top.get('nr', 0) <= NN and top.get('ni', 0) <= NN and top.get('s', 0) <= NS]
    print('subset n<=%d, s<=%d: %d conditions' % (NN, NS, len(sub)))
    for tgt in ('s1v', 'nr2', 'ni2', 'nr3', 'ni3'):
        path = os.path.join(RUNS, 'ax5_%d_%d_%s.ms' % (NN, NS, tgt))
        write_msolve(path, names, sub + [g[tgt] * g['tt'] - 1], p)
