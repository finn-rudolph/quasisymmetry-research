# Last updated 2026-11-26 10:53 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 3 (probe): in qexp's raw conditions (h0, g0, s0 symbolic, stages 5..L), the part of each
condition that is linear in the normals x = (s0, s_j, nr_j, ni_j) and contains the condition's highest background
a_n: its coefficient, a polynomial in (h0, g0, s0) and the other backgrounds, factored. Looks for factors 2h0 - g0 + c s0.
usage: swarm/sw run M98 swarm/M98/prior/lin_tau.py L"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp
from flint import fmpq_mpoly_ctx, Ordering

L = int(sys.argv[1])
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
ctx = E.ctx
print('== lin_tau.py L=%d built %.1fs; %d conditions' % (L, time.time() - t0, len(E.conditions)), flush=True)
isn = lambda n: (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
NX = [i for i, n in enumerate(names) if isn(n)]
NA = [i for i, n in enumerate(names) if n.startswith('a') and n.endswith('v')]
is0 = names.index('s0')
for st, lab, f in E.conditions:
    d = f.to_dict()
    top = max((i for i in NA if any(m[i] for m in d)), default=None)
    if top is None:
        print('-- stage %d %s: no background' % (st, lab))
        continue
    # terms with a_top to the first power, and of total normal degree <= 1 (s0 counted as a normal)
    sel = {}
    for m, co in d.items():
        if m[top] != 1:
            continue
        k = sum(m[i] for i in NX) + m[is0]
        if k > 1:
            continue
        mm = list(m); mm[top] = 0
        sel[tuple(mm)] = co
    if not sel:
        print('-- stage %d %s: top background %s, no term linear in it with normal degree <= 1' % (st, lab, names[top]))
        continue
    q = ctx.from_dict(sel)
    c, fl = q.factor()
    fs = ' * '.join('(%s)%s' % (str(fa)[:150], '^%d' % e if e > 1 else '') for fa, e in fl)
    print('-- stage %d %s: coefficient of %s (normal degree <= 1): %s * %s' % (st, lab, names[top], c, fs))
print('time %.1fs' % (time.time() - t0))
