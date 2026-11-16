"""Branch g = 0 along the line (W = 0 on l; dG = 0 on l).  chi's line data: k, h, gamma_5, ... (gamma_3 fixed by k, h).
T = 0, D = 0 are NECESSARY conditions (they do not involve u).  Slice: k0 = 1, h0 numeric; core: k1, h1, k2, h2, ...
Compare with the helicoid ODE  k' = k^2 + 3h^2,  h' = 2h^3/k  (M24 Lemma ODE)."""
import sys, time, random, subprocess, os, argparse
from pjet import *
from slice import dedupe, write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', type=int, default=3)
ap.add_argument('--timeout', type=int, default=300)
A = ap.parse_args()
p = A.p
num = {'k0': 1, 'h0': A.h0}
for j in range(A.L):
    num['g%d' % j] = 0
    num['a%d' % j] = 0
core = ['k1', 'h1', 'k2', 'h2', 'k3', 'h3']
E = Eng(p, A.L, num, core, extra_vars=['tt'], verbose=True)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
          % (w, el, E.core, E.pending, len(E.conditions), [len(f) for st, f in E.conditions][:12], [f.total_degree() for st, f in E.conditions][:12], time.time() - t0), flush=True)
    for st, f in E.conditions:
        if st == w and len(f) < 40:
            print('      cond:', f.factor())
k1, h1 = E.val['k1'], E.val['h1']
h0 = A.h0
T1 = k1 - (1 + 3 * h0 * h0)
T2 = h1 - 2 * h0 ** 3
print('helicoid targets: k1 - (k0^2+3h0^2) =', T1, ';  h1 - 2h0^3/k0 =', T2)
tt = E.gen['tt']
for nm, U in (('hel_k1', T1), ('hel_h1', T2)):
    if U.is_zero():
        print(nm, 'identically satisfied'); continue
    cl = [(0, f) for st, f in E.conditions] + [(0, U * tt - 1)]
    path = 'swarm/M25/runs/g0_%s_L%d.ms' % (nm, A.L)
    vs = write_msolve(path, E, cl, p)
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('   Rabinowitsch %s: vars %s rc %d %.1fs -> %s' % (nm, vs, rc, dt, txt.strip().replace('\n', ' ')[-80:]), flush=True)
