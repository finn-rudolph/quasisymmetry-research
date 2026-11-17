import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
from gb_slp import tracked_gb, express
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
print('Q_j: terms %s degrees %s' % ([len(q) for q in Q], [(S.deg(q, 'h0'), S.deg(q, 'g0')) for q in Q]), flush=True)
t0 = time.time()
basis = tracked_gb(S, act2)
print('basis size %d; leading monomials %s (%.1fs)' % (len(basis), [tuple(e for e in S.cof(k).monoms()[0] if e) for k in basis], time.time() - t0), flush=True)
for N in range(1, 8):
    kf = express(S, basis, S.P('12*h0^2-5*h0*g0-2') ** N)
    if kf is not None:
        print('d^%d expressed: element %d' % (N, kf)); break
print('SLP lines', len(S.lines), 'bytes', sum(len(l) for l in S.lines))
