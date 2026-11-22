"""Referee of M70: the dictionary nr2 = q/2 between M40's engine and CORE10, with a control.

q = 2 u2_200 is read from M56's Q-model (exact): u2_200 = -e3_3 - 2 h s. At slices with h != 1 and s != 0 the
characteristic polynomial of nr2 + 7 ni2 over EC9's jets (M70's even core) is compared with CORE10's (stage-9 core),
once with nr2 = -e3_3 - 2hs (M70) and once with nr2 = -e3_3 - 2s (M40 result.md Sec. 2, as written): only the first
may agree. ni2 = -e3_1 (from u1_200 = e3_1, r = 2 u1_200, ni2 = -r/2).
usage: ref_dictionary.py p h,g,s [h,g,s ...]
"""
import sys, os, pickle
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
for d in ('swarm/M70', 'swarm/M40', 'swarm/M46', ''):
    sys.path.insert(0, os.path.join(ROOT, d))
from flint import nmod_mpoly_ctx, Ordering
import crosscheck as cc
import m46lib

Q = pickle.load(open(os.path.join(os.environ['M70_TMP'], 'qmodel.pkl'), 'rb'))
nm = Q['names']
show = lambda k: ' + '.join('%s %s' % (c, '*'.join('%s^%d' % (nm[i], e) for i, e in enumerate(m) if e)) for m, c in Q['ex'][k].items())
print('Q-model: u2_200 = %s;  u1_200 = %s' % (show('u2_200'), show('u1_200')))
p = int(sys.argv[1])
core = m46lib.load_core('stage10')
X = m46lib.X
for arg in sys.argv[2:]:
    h, g, s = [int(x) for x in arg.split(',')]
    hgs = [h % p, g % p, s % p]
    c2 = nmod_mpoly_ctx.get(tuple(X + ['t']), p, Ordering.degrevlex)
    G2 = dict(zip(X + ['t'], c2.gens()))

    def at(f):
        d = {}
        for e, v in f.items():
            c = 0
            for a, cf in v.items():
                c = (c + cf * pow(hgs[0], a[0], p) * pow(hgs[1], a[1], p) * pow(hgs[2], a[2], p)) % p
            if c:
                d[tuple(e) + (0,)] = c
        return c2.from_dict(d)
    _, _, cp_c = cc.charpoly_t([at(f) for f in core[:5]] + [G2['t'] - (G2['nr2'] + 7 * G2['ni2'])], X + ['t'], p, 'rc10')
    ctx = nmod_mpoly_ctx.get(tuple(cc.CORE + ['t']), p, Ordering.degrevlex)
    G = dict(zip(cc.CORE + ['t'], ctx.gens()))
    ec9 = [cc.spec(f, p, hgs, ctx) for f in cc.E['core']]
    res = {}
    for lab, nr2 in (('-e3_3 - 2hs', -G['e3_3'] - 2 * h * s), ('-e3_3 - 2s', -G['e3_3'] - 2 * s)):
        _, _, cp_e = cc.charpoly_t(ec9 + [G['t'] - (nr2 + 7 * (-G['e3_1']))], cc.CORE + ['t'], p, 'rec9')
        res[lab] = (cp_e == cp_c)
    print('(%s) mod %d: char. polynomial of nr2 + 7 ni2 (degree %d) equal to CORE10\'s with nr2 = -e3_3 - 2hs: %s; '
          'with nr2 = -e3_3 - 2s: %s' % (arg, p, cp_c.degree(), res['-e3_3 - 2hs'], res['-e3_3 - 2s']), flush=True)
