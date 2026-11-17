import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
from gb_slp import tracked_gb, express
guards = ['g0', 'h0', '16*h0+g0']
S = SLP(os.path.join(RUNS, 'iib_L9.json'), guards)
order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
n = S.gen['nr3']
for k in active:
    S.set_shadow(k, n)
f = S.cof(active[0]); print('monomial order check:', f.monoms()[:3], str(f)[:60])
act2, piv2 = linear_elim(S, active, ['nr3', 'a3v', 'a4v'], verbose=False)
t0 = time.time()
basis = tracked_gb(S, act2)
print('basis:', [(str(S.cof(k)) if len(S.cof(k)) < 6 else len(S.cof(k))) for k in basis][-6:], '%.1fs' % (time.time() - t0))
kf = express(S, basis, S.gen['h0'])
print('h0 expressed:', kf, None if kf is None else S.el[kf])
print('SLP lines', len(S.lines), 'bytes', sum(len(l) for l in S.lines))
