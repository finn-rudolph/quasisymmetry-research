# Copy of swarm/M57/control/elim_line.py (M57) by M59, 2026-11-19 16:58: singrun imported from swarm/M57
"""Eliminant of a line system (cert_line.py format, parameter t) mod P: Singular, ring (jets, t) with the block
ordering (dp(jets), dp(t)); std; the generators in t alone (their gcd) = E(t).  Saves E's coefficients (low to high).
usage: elim_line.py SYS.json P OUT.npz [--seconds 1800]   (Singular through ../singrun.py: wall-clock + RSS guard)"""
import sys, os, json
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'M57'))
from singrun import run
sysf, P, outf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
secs = float(sys.argv[sys.argv.index('--seconds') + 1]) if '--seconds' in sys.argv else 1800
S = json.load(open(sysf))
names = S['vars']
def poly(p):
    ts = []
    for k, e, c in p['terms']:
        q = Fraction(c)
        v = q.numerator % P * pow(q.denominator, -1, P) % P
        mon = '*'.join(['t^%d' % k] * (k > 0) + ['%s^%d' % (n, a) for n, a in zip(names, e) if a])
        ts.append('%d%s' % (v, ('*' + mon) if mon else ''))
    return '+'.join(ts)
lines = ['ring r = %d, (%s,t), (dp(%d),dp(1));' % (P, ','.join(names), len(names)), 'option(redSB);',
         'ideal I = ' + ',\n'.join(poly(p) for p in S['polys']) + ';',
         'ideal G = std(I);', 'int i; poly E = 0;',
         'for (i = 1; i <= ncols(G); i++) { if (G[i] == subst(G[i], %s)) { E = gcd(E, G[i]); } }' % ', '.join('%s, 0' % n for n in names),
         'print("EDEG " + string(deg(E)));',
         'for (i = 0; i <= deg(E); i++) { print("ECO " + string(i) + " " + string(leadcoef(jet(E, i) - jet(E, i - 1)))); }',
         'print("END"); quit;']
fn = outf + '.sing'
open(fn, 'w').write('\n'.join(lines) + '\n')
rc, el, peak, why = run(fn, fn + '.out', secs, 2.5)
txt = open(fn + '.out').read().split('\n')
print('Singular rc %s, %.1f s, peak %.2f GB %s' % (rc, el, peak, why or ''))
ed = [l for l in txt if l.startswith('EDEG')]
assert 'END' in txt and ed, txt[:5]
d = int(ed[0].split()[1])
co = [0] * (d + 1)
for l in txt:
    if l.startswith('ECO '):
        _, i, c = l.split()
        co[int(i)] = int(c) % P
print('eliminant degree', d)
np.savez_compressed(outf, P=P, E=np.array(co, dtype=np.int64))
