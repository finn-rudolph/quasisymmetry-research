# Last updated 2026-11-19 10:34 by M54
"""Second engine on slices (K57) for the raw stage-10 conditions on the line g0 = -16 h0 (s0 = 0, n2 = 0).

Engine 2: M50's independently written exporter e50 (swarm/M50/e50.py: Cartesian residuals of T and D, its own c-jet
elimination; no code shared with qexp), at the point (h0, g0, s0) = (h, -16 h, 0) mod P, then nr2 = ni2 = 0.
Engine 1: qexp's line dump swarm/M54/runs/iib_A_L10.json (= M31's runs/iib_A_L10.json) evaluated at h0 = h mod P.
Tests (Singular in characteristic P; text written here, not through qslib):
  (L) e50's first-principles line check of its coordinate map (E.linecheck(7)) holds;
  (A) the ideals agree: every e50 condition reduces to 0 modulo std(qexp conditions) and vice versa, for stage <= 9 and
      for stage <= 10;
  (B) the statement on the slice from e50 alone: std(e50 conditions, tt*s1v - 1) = <1>;
  (C) negative control: the monomial a2v added to one e50 stage-10 condition: (A) at stage 10 must fail.
usage: engine2_slice.py h [P]      (h an integer, taken mod P)"""
import sys, os, json, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M50'))
sys.path.insert(0, HERE)
from e50 import Exporter, eliminate_cjets
from singrun import run as singrun

h = int(sys.argv[1])
P = int(sys.argv[2]) if len(sys.argv) > 2 else 2147483629
h %= P
t0 = time.time()
E = Exporter(10, point=(h, (-16 * h) % P, 0), p=P, verbose=False)
raw = E.raw()
lc = E.linecheck(7)
conds, log = eliminate_cjets(E, raw, verbose=False)
M = {w: [str(f).replace(' ', '') for lab, f in conds[w]] for w in conds}
print('e50 at h0 = %d, g0 = -16 h0, s0 = 0 mod %d: line check %s; conditions per stage %s (%.1fs)' % (
    h, P, all(lc.values()), {w: len(M[w]) for w in M}, time.time() - t0))
D = json.load(open(os.path.join(ROOT, 'swarm', 'M54', 'runs', 'iib_A_L10.json')))
names = D['names']
Q = {}
for st, lab, poly in D['conds']:
    terms = []
    for key, v in poly.items():
        ex = [int(e) for e in key.split(',')]
        a = v.split('/')
        c = int(a[0]) * pow(int(a[1]) if len(a) > 1 else 1, -1, P) % P
        mon = []
        for n, e in zip(names, ex):
            if n == 'h0':
                c = c * pow(h, e, P) % P
            elif e:
                mon.append('%s^%d' % (n, e))
        if c:
            terms.append('*'.join([str(c)] + mon))
    Q.setdefault(st, []).append('+'.join(terms) if terms else '0')
print('qexp line dump at the same point: conditions per stage %s' % {w: len(Q.get(w, [])) for w in range(5, 11)})
jets = [n for n in E.names if not n.startswith(('u', 'v'))] + ['tt']
assert all(n in jets for n in names if n != 'h0'), 'qexp variable missing in e50 names'
lst = lambda L: ',\n'.join(L) if L else '0'
M9 = [f for w in range(5, 10) for f in M.get(w, [])]
M10 = M9 + M.get(10, [])
Q9 = [f for w in range(5, 10) for f in Q.get(w, [])]
Q10 = Q9 + Q.get(10, [])
bad = list(M10)
k = len(M9)                                  # first stage-10 condition of e50: add the monomial a2v (a2 is free on the
bad[k] = bad[k] + '+a2v'                     # symmetric family s = n = 0, so this changes the ideal)
L = ['ring R = %d, (%s), dp;' % (P, ','.join(jets)), 'option(redSB);', 'int t0 = timer;']
for nm, F in (('M9', M9), ('M10', M10), ('Q9', Q9), ('Q10', Q10), ('BAD', bad)):
    L.append('ideal %s = %s;' % (nm, lst(F)))
    if nm[0] in 'MB':
        L.append('%s = subst(%s, nr2, 0); %s = subst(%s, ni2, 0);' % (nm, nm, nm, nm))
L += ['ideal SQ9 = std(Q9); ideal SM9 = std(M9); ideal SQ10 = std(Q10); ideal SM10 = std(M10);',
      'print("DIM9 " + string(dim(SQ9)) + " " + string(dim(SM9)) + " DIM10 " + string(dim(SQ10)) + " " + string(dim(SM10)));',
      'print("A9 " + string(size(reduce(M9, SQ9)) == 0 && size(reduce(Q9, SM9)) == 0));',
      'print("A10 " + string(size(reduce(M10, SQ10)) == 0 && size(reduce(Q10, SM10)) == 0));',
      'ideal R10 = M10, tt*s1v - 1; ideal SR = std(R10); print("B " + string(size(SR) == 1 && deg(SR[1]) == 0));',
      'ideal SB = std(BAD); print("C " + string(size(reduce(BAD, SQ10)) == 0 && size(reduce(Q10, SB)) == 0));',
      'print("END " + string(timer - t0));', 'quit;']
tag = os.path.join(HERE, 'work', 'e2_%d_%d' % (h, P))
open(tag + '.sing', 'w').write('\n'.join(L) + '\n')
rc, el, peak, why = singrun(tag + '.sing', tag + '.out', 900, 2.8)
txt = open(tag + '.out').read().split('\n')
errs = [l for l in txt if l.lstrip().startswith('?')]
fl = {l.split()[0]: l.split()[1:] for l in txt if l.split() and l.split()[0] in ('DIM9', 'A9', 'A10', 'B', 'C', 'END')}
print('Singular: rc %s, %.1f s, peak %.2f GB%s, error lines %d; %s' % (rc, el, peak, ' KILLED ' + why if why else '',
                                                                      len(errs), fl))
ok = (rc == 0 and not why and not errs and all(lc.values()) and fl.get('A9') == ['1'] and fl.get('A10') == ['1']
      and fl.get('B') == ['1'] and fl.get('C') == ['0'] and 'END' in fl)
print('RESULT: %s (h0 = %d, P = %d): raw ideals equal at stage <= 9 and <= 10: %s; e50 + tt*s1v - 1 = <1>: %s; '
      'faulted e50 row detected: %s' % ('AGREE' if ok else 'DISAGREE', h, P, fl.get('A9') == ['1'] and fl.get('A10') == ['1'],
                                        fl.get('B') == ['1'], fl.get('C') == ['0']))
for f in (tag + '.sing', tag + '.out'):
    os.remove(f)
