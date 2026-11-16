"""Umbilic line (h = 0 on l: B0 has a constant direction along l), s g != 0.  Slice: k0 = 1, a0, g0, s0 numeric
(optionally k1), h_j = 0 for all j; core: k1, k2, k3, g1, g2.  Engine to nominal stage L, msolve leading ideal."""
import sys, time, random, argparse
from pjet import *
from slice import dedupe, write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--k1', type=int, default=None)
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--msfrom', type=int, default=7)
ap.add_argument('--tag', default='h0')
ap.add_argument('--maxlevel', type=int, default=10**6)
A = ap.parse_args()
p = A.p
random.seed(A.seed)
a0, g0, s0 = [random.randrange(2, 30) for _ in range(3)]
num = {'k0': 1, 'a0': a0, 'g0': g0}
for j in range(A.L):
    num['h%d' % j] = 0
core = ['k1', 'k2', 'k3', 'g1', 'g2']
if A.k1 is not None:
    num['k1'] = A.k1; core.remove('k1')
print('umbilic slice: p=%d k0=1 h=0 a0=%d g0=%d s0=%d k1=%s' % (p, a0, g0, s0, A.k1), flush=True)
E = Eng(p, A.L, num, core, verbose=True)
E.max_level = A.maxlevel
k1 = E.val['k1']
h0 = 0
E.val['a1'] = (E.c(4 * s0 - 4 * h0 + 4 * (1 + h0 * h0) * a0 + (1 + a0 * a0) * g0) - k1 * (2 * a0)) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    conds = E.conditions
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
          % (w, el, E.core, E.pending, len(conds), [len(f) for st, f in conds][:12], [f.total_degree() for st, f in conds][:12], time.time() - t0), flush=True)
    for st, f in conds:
        if st == w and len(f) <= 12:
            print('      cond:', f.factor())
    if conds and w >= A.msfrom:
        path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, w)
        vs = write_msolve(path, E, conds, p)
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        print('   msolve stage %d: vars %s rc %d %.1fs -> %s' % (w, vs, rc, dt, txt.strip().replace('\n', ' ')[-70:]), flush=True)
