"""print, for each condition of an elim text file, the variables occurring linearly and (if short) their coefficients
usage: look_elim.py <elim.txt> [max terms of a coefficient to print]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slp import parse_poly
from flint import fmpq_mpoly_ctx, Ordering
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 6
names = None; conds = []
for line in open(sys.argv[1]):
    if line.startswith('NAMES '):
        names = line[6:].strip().split(',')
        ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex); ix = {n: i for i, n in enumerate(names)}
    elif line.startswith('COND '):
        _, st, ps = line.split(' ', 2)
        conds.append((int(st), parse_poly(ps.strip(), ctx, ix)))
PAR = ('h0', 'g0', 's0')
for st, f in conds:
    dg = f.degrees()
    lin = []
    for i, n in enumerate(names):
        if dg[i] == 1 and n not in PAR:
            cf = f.derivative(i)
            lin.append('%s: %s' % (n, cf.factor() if len(cf) <= mx else '<%d terms in %s>' % (len(cf), [m for m, d in zip(names, cf.degrees()) if d])))
    print('stage %d, %d terms: degrees %s' % (st, len(f), {n: d for n, d in zip(names, dg) if d and n not in PAR}))
    for l in lin:
        print('      linear in', l[:230])
