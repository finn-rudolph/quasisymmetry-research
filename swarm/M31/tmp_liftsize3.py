import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
S = SLP(os.path.join(RUNS, 'iib_L9.json'), ['g0', 'h0', '16*h0+g0'])
order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
n = S.gen['nr3']
for k in active:
    S.set_shadow(k, n)
act2, piv2 = linear_elim(S, active, ['nr3', 'a3v', 'a4v'], verbose=False)
cof = [S.cof(k) for k in act2]
for tg in ('h0', 'g0*h0*(16*h0+g0)', 'g0^2*h0^2*(16*h0+g0)^2', 'h0^3'):
    t0 = time.time()
    us = sing_lift([str(f) for f in cof], tg, ['a2v', 'h0', 'g0'])
    print('target %s:' % tg, None if us is None else ('chars %s' % [len(u) for u in us], 'terms %s' % [u.count('*') for u in us]), '%.1fs' % (time.time() - t0), flush=True)
