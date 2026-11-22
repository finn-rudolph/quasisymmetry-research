"""M71 prior: degrees of T^1_1, D^1_1 in gamma_5, gamma_5' (and conjugates), as used by swarm/M25/t13_stage6.py's
elim5 (powers pa = d0 + 2 d1 of aT and pb = e0 + 2 e1 of conj(aT)).  Read-only use of M25's tower.py; writes nothing.
Only the normalisation phase of cart_L13.py depends on these numbers (wrong numbers make the T11/D11 tests fail)."""
import sys, time
sys.path.insert(0, 'swarm/M25')
from tower import generators
t0 = time.time()
R, S, gens = generators(6)
G = {g['name']: g['f'] for g in gens}
idx = [R.idx[n] for n in ('G5_0', 'K5_0', 'G5_1', 'K5_1')]
for nm in ('T^1_1', 'D^1_1'):
    d0, e0, d1, e1 = [G[nm].degrees()[i] for i in idx]
    print(nm, 'degrees in (G5_0, K5_0, G5_1, K5_1):', (d0, e0, d1, e1), ' pa, pb =', d0 + 2 * d1, e0 + 2 * e1)
print('time', round(time.time() - t0, 1), 's')
