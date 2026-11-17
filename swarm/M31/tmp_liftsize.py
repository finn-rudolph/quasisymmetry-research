import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
guards = ['g0', 'h0', '16*h0+g0', '12*h0^2-5*h0*g0-2']
S = SLP(os.path.join(RUNS, 'iib_L9.json'), guards)
order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
n = S.gen['nr3']
for k in active:
    S.set_shadow(k, n)
lin = [k for k in active if S.deg(S.cof(k), 'a3v') == 0 and S.deg(S.cof(k), 'a4v') == 0]
k1, k4 = lin
ka2 = S.step([(k1, S.one), (k4, S.one)]); S.set_shadow(ka2, n)
kn = S.psub(k1, ka2, 'a2v')
rest = []
for k in active:
    if k in (k1, k4):
        continue
    k2 = S.psub(k, ka2, 'a2v')
    k2 = S.psub(k2, kn, 'nr3')
    rest.append(k2)
rest = dedupe(S, rest)
act2, piv2 = linear_elim(S, rest, ['a3v', 'a4v'], verbose=False)
Q = [S.cof(k) for k in act2]
for N in (4, 5, 6, 8):
    t0 = time.time()
    us = sing_lift([str(q) for q in Q], '(12*h0^2-5*h0*g0-2)^%d' % N, ['h0', 'g0'])
    print('N = %d:' % N, None if us is None else ('chars %s' % [len(u) for u in us], 'terms %s' % [u.count('h0') for u in us]), '%.1fs' % (time.time() - t0), flush=True)
