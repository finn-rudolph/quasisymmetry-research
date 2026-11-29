"""Test E: symmetric jets (s = 0, m'' = 0 along l; chart values s_j = 0, n_j = 0, a_n random, c-jets solved by the
project's exporter) satisfy my conditions of nominal stage <= 9 and have s0 = s1 = 0, n2 = n3 = 0."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M31')
from mine import *
from check_A import tofr, F2q
from qexp import QEng
L = 9
ok = True
for seed in (51, 52):
    rng = random.Random(seed)
    h, g = rand_q(rng), rand_q(rng)
    while g == 0:
        g = rand_q(rng)
    E = QEng(L, h0=str(h), g0=str(g), s0='0', verbose=False)
    for w in range(5, L + 1):
        E.solve_stage(w)
    vals = {}
    for nm in E.names:
        if nm.startswith('a') and nm.endswith('v'): vals[nm] = rand_q(rng)
        else: vals[nm] = Fr(0)
    vals.update({'h0': h, 'g0': g, 'zg': 1 / g})
    args = [F2q(vals[nm]) for nm in E.names]
    raw = [tofr(f(*args)) for st, lab, f in E.conditions]
    ser, ls = E.chi_at_stage(L)
    chi = {k: tofr(p(*args)) for k, p in ser[0].items()}
    chi = {k: v for k, v in chi.items() if v != 0}
    J = Jet(chi, L - 3)
    c = J.conditions(L)
    s = J.s_series(1); m = J.m_series(3)
    q = (J.params() == (h, g) and s == [0, 0] and m[2] == (0, 0) and m[3] == (0, 0) and J.c(J.u[2]) == 0)
    print('E seed=%d (h0,g0)=(%s,%s): project raw conditions (%d) vanish: %s; my %d conditions of nominal stage <= %d vanish: %s;'
          ' s0 = s1 = 0, n2 = n3 = 0, axis-type: %s' % (seed, h, g, len(raw), all(x == 0 for x in raw), len(c), L,
                                                        all(v == 0 for v in c.values()), q))
    ok &= all(v == 0 for v in c.values()) and q
print('ALL OK' if ok else 'FAILURE')
