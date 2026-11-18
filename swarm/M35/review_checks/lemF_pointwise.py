"""Referee check: Lemma F_p's induction at finite order, in the POINTWISE engine (pcross), with all nonlinear terms,
independent of lin.py / cross.py / rem.py.  Stage L, hypothesis (H_2) imposed: s0 = s1 = 0, n2 = n3 = 0.  Lemma F_p
predicts (H_(L-5)): s_n = 0 for n <= L-6 and nr_n = ni_n = 0 for n <= L-4.  Writes one msolve file per target
(Rabinowitsch 1 - tau*target) into the directory given; the shell runs msolve."""
import sys, os
from fractions import Fraction
from pcross import crossing, conditions
L = int(sys.argv[1]); p = int(sys.argv[2]); out = sys.argv[3]; tag = sys.argv[4]
par = dict(zip(('h0', 'g0', 'p0', 'l0'), (Fraction(x) for x in sys.argv[5:9])))
par['s0'] = Fraction(0)
SB, LS, info = crossing(L, par, p=p, s0zero=True, n2zero=True, extra_zero=('s1', 'nr3', 'ni3'), verbose=False)
cs = conditions(SB, LS, L)
polys = []
seen = set()
for n, nm, r, f in cs:
    s = str(f)
    if s not in seen and not f.is_zero():
        seen.add(s); polys.append(s.replace(' ', ''))
used = set()
for n, nm, r, f in cs:
    for i, dg in enumerate(f.degrees()):
        if dg:
            used.add(SB.names[i])
vs = [n for n in SB.names if n in used]
targets = ['s%d' % n for n in range(2, L - 5)] + ['nr%d' % n for n in range(4, L - 3)] + ['ni%d' % n for n in range(4, L - 3)]
print('%s: stage %d, (h0,g0,p0,l0) = %s, hh = %s: %d conditions in %d unknowns; targets %s'
      % (tag, L, [str(par[k]) for k in ('h0', 'g0', 'p0', 'l0')], info['hh'], len(polys), len(vs), ' '.join(targets)))
for t in targets:
    if t not in vs:
        print('   target %s does not occur' % t); continue
    with open(os.path.join(out, '%s_%s.ms' % (tag, t)), 'w') as fh:
        fh.write(','.join(['tau'] + vs) + '\n%d\n' % p)
        fh.write(',\n'.join(['1-tau*%s' % t] + polys) + '\n')
