"""M108 prior-art check: summary of the circuits' denominators (table of PRIOR_ART.md Sec. 3, T2-T3).
Last updated 2026-11-27 10:41 by the prior-art check of M108 (Claude Opus 5.5)

usage: swarm/sw run M108 swarm/M108/prior/summary108.py SCRATCH E2LOG
For each circuit directory under SCRATCH with a den_<P>.json: the line, the target power, the support size, the
square size, the column order, the denominator degree and factor profile, and on h = 3 mod 65521 whether it contains
C_V (s + 576/29) and f_13 (E_2 / (s^6 (s + 576/29)) from E2LOG, a jump108.py log at h = 3, p = 65521). Then the
pairwise gcds (guard powers of s removed) of the h = 3 circuits mod 65521, and of the two h = 5 circuits.
"""
import json, os, re, sys
from flint import nmod_poly

scr, e2log = sys.argv[1], sys.argv[2]
P = 65521
txt = open(e2log).read()
expr = re.search(r'^e2: (.*)$', txt, re.M).group(1).replace(' ', '')
coef = {}
for sign, c, mon in re.findall(r'([+-]?)(\d*)\*?(s(?:\^\d+)?)?', expr):
    if not c and not mon:
        continue
    e = 0 if not mon else (1 if mon == 's' else int(mon[2:]))
    coef[e] = (coef.get(e, 0) + (-1 if sign == '-' else 1) * (int(c) if c else 1)) % P
E2 = nmod_poly([coef.get(i, 0) for i in range(max(coef) + 1)], P)
sv = nmod_poly([0, 1], P)
lcv = nmod_poly([576 * pow(29, -1, P) % P, 1], P)          # s + 576/29


def strip_s(f):
    k = 0
    while f.degree() > 0 and int(f.coeffs()[0]) == 0:
        f, k = f // sv, k + 1
    return f, k


E2s, _ = strip_s(E2)
f13 = E2s // lcv
assert f13.degree() == 13 and (E2s % lcv).degree() < 0
dens = {}
for d in sorted(os.listdir(scr)):
    fn = os.path.join(scr, d, 'den_%d.json' % P)
    if not os.path.isfile(fn):
        continue
    S = json.load(open(os.path.join(scr, d, 'system.json')))
    st = json.load(open(os.path.join(scr, d, 'struct.json')))
    sp = json.load(open(os.path.join(scr, d, 'support.json')))
    D = json.load(open(fn))
    den = nmod_poly(D['coeffs'], P)
    src = S.get('source', {})
    line = ('h = %s' % src.get('h')) if not src.get('gen') else ('(h, s) = (a + b t, c + d t), (a, b, c, d) = %s'
                                                                 % src.get('gen'))
    rhs = S.get('rhs')
    prof = {}
    for f, e in den.factor()[1]:
        prof[(f.degree(), e)] = prof.get((f.degree(), e), 0) + 1
    on3 = src.get('h') == '3' and not src.get('gen')
    extra = ''
    if on3:
        dens[d] = den
        extra = '; contains C_V: %s, f_13: %s' % ((den % lcv).degree() < 0, (den % f13).degree() < 0)
    if src.get('h') == '5' and not src.get('gen'):
        dens[d] = den
    print('%-12s %s; rhs %s; support %d; square %d; order %s; den degree %d (N %d)%s' % (
        d, line, rhs, sum(map(len, sp['support'])), len(st['pivots']), st['order'], den.degree(), D['N'], extra))
    print('             profile %s' % ' '.join('%d^%d x%d' % (a, b, c) for (a, b), c in sorted(prof.items())))
names = sorted(dens)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        if (a.endswith('_h5')) != (b.endswith('_h5')):
            continue
        g, k = strip_s(dens[a].gcd(dens[b]))
        fac = [(f.degree(), e) for f, e in g.factor()[1]] if g.degree() > 0 else []
        print('gcd %-11s %-11s s^%d * degree %d %s' % (a, b, k, g.degree(), fac))
