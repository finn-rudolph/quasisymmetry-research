"""M42: mixed volume of the symbolic stage-9 core under linear substitutions of the variables (generic supports)."""
import sys, os, subprocess, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from flint import fmpq_mpoly_ctx, Ordering, fmpq
names = PARS + X + ['u']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, ctx.gens()))
def to_flint(q):
    d = {}
    for e, cp in q.items():
        for a, c in cp.items():
            d[tuple(list(a) + list(e) + [0])] = fmpq(c.numerator, c.denominator)
    return ctx.from_dict(d)
sym = [to_flint(q) for q in load_sym()]
def supports(polys, xs):
    ix = [names.index(v) for v in xs]
    out = []
    for f in polys:
        s = set()
        for mon in f.monoms():
            s.add(tuple(mon[i] for i in ix))
        s.add(tuple([0] * len(xs)))
        out.append(sorted(s))
    return out
def mv(sups, tag):
    path = os.path.join(RUNS, 'mv_%s.txt' % tag)
    with open(path, 'w') as fh:
        fh.write('\n\n'.join('\n'.join(' '.join(map(str, e)) for e in s) for s in sups) + '\n')
    r = subprocess.run(['julia', '--startup-file=no', os.path.join(HERE, 'jl', 'mv.jl'), path], capture_output=True, text=True, timeout=600)
    return r.stdout.strip().replace('\n', ' | ') + r.stderr[-300:]
print('original:', mv(supports(sym, X), 'orig'))
subs = {
  's1 = u - ni2': ('s1v', G['u'] - G['ni2'], ['u', 's2v', 'nr2', 'nr3', 'ni2']),
  'ni2 = u - s1': ('ni2', G['u'] - G['s1v'], ['s1v', 's2v', 'nr2', 'nr3', 'u']),
}
for k, (v, expr, xs) in subs.items():
    imgs = list(ctx.gens()); imgs[names.index(v)] = expr
    new = [f.compose(*imgs) for f in sym]
    print(k, ':', mv(supports(new, xs), v))
