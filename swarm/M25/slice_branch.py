"""Slices of the line system on the branches defined by identities along the line (numeric parameters, mod p).

  --strain0 1   s = 0 identically (a(x) from (E0) with s = 0);  targets U_re, U_im (Rabinowitsch)
  --h0 1        h = 0 identically (umbilic line)
  --e0 1        8kh + g = 0 identically (the guard of Proposition 4 (b)); g(x) := -8 k(x) h(x)
Without --strain0 the question is consistency (unit ideal) and s0 is a numeric parameter.
k0 = 1; the numeric parameters among (h0, a0, g0, s0) are random (seed) or given by --pars h0,a0,g0,s0."""
import sys, time, random, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pjet import *
from slice import dedupe, write_msolve, run_msolve
from math import comb

ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--pars', default='')
ap.add_argument('--strain0', type=int, default=0)
ap.add_argument('--h0', type=int, default=0)
ap.add_argument('--e0', type=int, default=0)
ap.add_argument('--timeout', type=int, default=300)
ap.add_argument('--tag', default='br')
ap.add_argument('--quiet', type=int, default=1)
ap.add_argument('--keep', type=int, default=0)   # only export the Rabinowitsch inputs (run msolve separately, outside ulimit)
ap.add_argument('--maxlevel', type=int, default=10**6)
A = ap.parse_args()
p = A.p
random.seed(A.seed)
if A.pars:
    h0, a0, g0, s0 = [int(v) % p for v in A.pars.split(',')]
else:
    h0, a0, g0, s0 = [random.randrange(2, 30) for _ in range(4)]
if A.h0:
    h0 = 0
if A.e0:
    g0 = (-8 * h0) % p
num = {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
if A.h0:
    for j in range(A.L):
        num['h%d' % j] = 0
    core = [c for c in core if c[0] != 'h']
if A.e0:
    core = [c for c in core if c[0] != 'g']
desc = 'k0=1 h0=%d a0=%d g0=%d' % (h0, a0, g0) + ('' if A.strain0 else ' s0=%d' % s0)
print('branch slice [%s%s%s] p=%d %s' % ('s=0 ' if A.strain0 else '', 'h=0 ' if A.h0 else '', '8kh+g=0 ' if A.e0 else '', p, desc), flush=True)
E = Eng(p, A.L, num, core, extra_vars=['tt'], verbose=not A.quiet)
E.strain_zero = bool(A.strain0)
E.max_level = A.maxlevel
if not A.strain0:
    k1 = E.val['k1']
    E.val['a1'] = (E.c(4 * s0 - 4 * h0 + 4 * (1 + h0 * h0) * a0 + (1 + a0 * a0) * g0) - k1 * (2 * a0)) * pow(2, -1, p)


def set_g(j):
    """g_j = D^j(-8 k h) from the current values of the jets of k and h"""
    tot = E.zero
    for i in range(j + 1):
        tot = tot + E.val['k%d' % i] * E.val['h%d' % (j - i)] * comb(j, i)
    E.val['g%d' % j] = tot * (p - 8)


t0 = time.time()
if A.e0:
    for j in range(1, 3):
        set_g(j)
for w in range(5, A.L + 1):
    if A.e0 and w - 3 >= 3:
        for nm in ('k%d' % (w - 3), 'h%d' % (w - 3)):
            if nm not in E.val:               # lower-stage jet not yet valued: keep it as a pending variable
                E.val[nm] = E.gen[nm]
                if nm not in E.pending:
                    E.pending.append(nm)
        set_g(w - 3)
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
print('   after stage %d: core %s; pending %s; %d conditions, terms %s (%.1fs)'
      % (A.L, E.core, E.pending, len(E.conditions), [len(f) for st, f in E.conditions][:14], time.time() - t0), flush=True)
if A.strain0:
    kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
    ax = E.a_series_zero_strain(kx, hx, gx, 2)
    a_0, a_1, a_2 = ax[0], ax[1], ax[2] * 2
    k_0, k_1, h_0, h_1 = E.val['k0'], E.val['k1'], E.val['h0'], E.val['h1']
    Ure = a_1 * h_0 * (-2) + (k_0 * k_0 - h_0 * h_0 - k_1) + (k_0 * h_0 * 2 - h_1) * a_0
    Uim = -a_2 + a_1 * k_0 * 2 + (k_0 * h_0 * 2 - h_1) - (k_0 * k_0 - h_0 * h_0 - k_1) * a_0
    tt = E.gen['tt']
    for nm, U in (('U_re', Ure), ('U_im', Uim)):
        if U.is_zero():
            print('   %s vanishes identically' % nm); continue
        cl = list(E.conditions) + [(0, U * tt - 1)]
        path = 'swarm/M25/runs/%s_%s_L%d.ms' % (A.tag, nm, A.L)
        vs = write_msolve(path, E, cl, p)
        if A.keep:
            print('   EXPORTED', path, 'vars', vs, flush=True); continue
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        tail = txt.strip().replace('\n', ' ')
        print('   RESULT %s in radical: %s (rc %d, %.1fs, %d vars)' % (nm, 'YES [1]' if tail.endswith('[1]:') and 'length of basis:      1 element' in tail else 'NO/UNDECIDED: ' + tail[-80:], rc, dt, len(vs)), flush=True)
        os.remove(path)
else:
    path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
    vs = write_msolve(path, E, E.conditions, p)
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    tail = txt.strip().replace('\n', ' ')
    print('   RESULT unit ideal: %s (rc %d, %.1fs, %d vars)' % ('YES [1]' if tail.endswith('[1]:') and 'length of basis:      1 element' in tail else 'NO/UNDECIDED: ' + tail[-80:], rc, dt, len(vs)), flush=True)
    os.remove(path)
