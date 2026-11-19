# Last updated 2026-11-19 09:55 by M53
"""Probe: model-J (AX0)(ii) core (s = 0, g1 promoted, top-down monomial pivots; M48 j48.py, mod p), specialised at
h = h0, g1 kept as an unknown; write a Singular std/lift probe with g1*T2 - 1 and target*T - 1.
usage: probe_j_ii_pt.py L p h0 target task seconds"""
import sys, os, time
sys.path.insert(0, 'swarm/M48'); sys.path.insert(0, 'swarm/M53')
import j48
from singrun import run
L, p, h0, tg, task, sec = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], float(sys.argv[6])
C, names, eqs, par_idx, info = j48.build_raw(L, h='sym', s='0', p=p, g1par=True, quiet=True)
core, piv, guards, nonmono = j48.eliminate(eqs, C, names, par_idx, order='top', verbose=False)
ih = names.index('h')
gens = list(C.gens()); sub = list(gens); sub[ih] = C.constant(h0)
core = [f.compose(*sub) for f in core]
core = [f for f in core if f]
act = j48.active(core, names)
print('core at h = %d: %d eqs, active %s, terms %d, max deg %d' % (h0, len(core), act, sum(len(f) for f in core),
      max(int(f.total_degree()) for f in core)))
def sp(f):
    s = []
    for m, c in f.to_dict().items():
        mon = '*'.join('%s^%d' % (names[j].replace('omega', 'g1') if names[j] != 'g1' else 'g1', e) for j, e in enumerate(m) if e)
        s.append('%d%s' % (int(c), '*' + mon if mon else ''))
    return '+'.join(s)
vs = [n if n != 'omega' else 'g1' for n in act] + ['T2', 'T']
body = ['ring r = %d, (%s), dp;' % (p, ','.join(vs)), 'option(redSB);',
        'ideal I = %s, g1*T2-1, %s*T-1;' % (',\n'.join(sp(f) for f in core), tg),
        'int t0 = timer; system("--ticks-per-sec", 1000); t0 = timer;']
if task == 'std':
    body.append('ideal G = std(I); print("STD size " + string(size(G)) + " first " + string(G[1]) + " ms " + string(timer - t0));')
else:
    body.append('matrix T = lift(I, ideal(1)); print("LIFT ms " + string(timer - t0));')
    body.append('int i; int tot = 0; int nz = 0; int md = 0; for (i = 1; i <= nrows(T); i++) { tot = tot + size(T[i,1]); if (T[i,1] != 0) { nz++; if (deg(T[i,1]) > md) { md = deg(T[i,1]); } } }')
    body.append('print("TOTAL terms " + string(tot) + " nonzero cofactors " + string(nz) + " of " + string(nrows(T)) + " maxdeg " + string(md));')
body.append('quit;')
f = 'swarm/M53/runs/ax0/jii_L%d_h%d_%s.%s.sing' % (L, h0, tg, task)
open(f, 'w').write('\n'.join(body) + '\n')
rc, el, peak, why = run(f, f + '.out', sec, 2.5)
print(open(f + '.out').read()[-600:]); print('rc', rc, 'elapsed %.1f s peak %.2f GB' % (el, peak), why or '')
