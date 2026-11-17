"""write a Singular script from an *_elim.pkl: ideal of the reduced conditions + Rabinowitsch for a target.
usage: sing_from_elim.py <elim.pkl> <out.sing> <target var> [extra guard vars,...] [ordering]"""
import sys, pickle
from flint import fmpq_mpoly_ctx, fmpq, Ordering
d = pickle.load(open(sys.argv[1], 'rb'))
out, tgt = sys.argv[2], sys.argv[3]
gv = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] else []
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
def mk(dd):
    return ctx.from_dict({m: fmpq(*[int(t) for t in (c.split('/') + ['1'])[:2]]) for m, c in dd.items()})
polys = [mk(dd) for st, dd in d['polys']]
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys)]
# variable order: tt, then a's (highest first), then unknowns, then parameters
avars = sorted([n for n in used if n[0] == 'a'], key=lambda n: -int(n[1:-1]))
unk = [n for n in used if n[0] in 'sn']
par = [n for n in used if n in ('h0', 'g0', 's0')]
order = ['tt'] + avars + unk + par
with open(out, 'w') as fh:
    fh.write('ring r = 0, (%s), dp;\noption(redSB);\n' % ','.join(order))
    fh.write('ideal I = %s;\n' % ',\n'.join(str(f) for f in polys))
    fh.write('ideal J = I, 1 - tt*%s;\n' % '*'.join([tgt] + gv))
    fh.write('int t0 = timer; ideal G = std(J); print("STD size:"); size(G); print("first:"); G[1];\nquit;\n')
print('written', out, 'variables', order, len(polys), 'polys')
