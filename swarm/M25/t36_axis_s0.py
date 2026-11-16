"""Axis-type point with zero strain AT THE POINT (a0 = 0, s0 = 0; no line condition): does the pointwise system force
s'(x0) = 0, U(x0) = 0?  Slice: k0 = 1, h0, g0 numeric; all other jets free.  Rabinowitsch at nominal stage L.
First the conditions alone are checked to be consistent (otherwise the radical statements are vacuous)."""
import sys, random, argparse, os
from pjet import *
from slice import dedupe, write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', type=int, default=3)
ap.add_argument('--g0', type=int, default=5)
A = ap.parse_args()
p = A.p; h0, g0 = A.h0, A.g0
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
E = Eng(p, A.L, {'k0': 1, 'h0': h0, 'a0': 0, 'g0': g0}, core, extra_vars=['tt'], verbose=False)
a1v = (g0 - 4 * h0) * pow(2, -1, p) % p          # (E0) at a = 0, s = 0, k = 1:  2 a' = g - 4h
E.val['a1'] = E.c(a1v)
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
print('axis point with s = 0: h0=%d g0=%d; after stage %d: core %s, pending %s, %d conditions' % (h0, g0, A.L, E.core, E.pending, len(E.conditions)))
k1, h1, g1, a2 = E.val['k1'], E.val['h1'], E.val['g1'], E.val['a2']
# 4 s1 = 2 (2 k1 a1 + a2) + 4 (k1 h0 + h1) - 4 (1 + h0^2) a1 - g1     (derivative of (E0) at a0 = 0, s0 = 0, k0 = 1)
s1x4 = (k1 * (2 * a1v) + a2) * 2 + (k1 * h0 + h1) * 4 - g1 + E.c(-4 * (1 + h0 * h0) * a1v)
# U at a = 0: U_re = k^2 - h^2 - k' - 2 h a',  U_im = -a'' + 2 k a' + 2kh - h'
Ure = E.c(1 - h0 * h0 - 2 * h0 * a1v) - k1
Uim = -a2 + E.c(2 * a1v + 2 * h0) - h1
tt = E.gen['tt']
# non-vacuity: the conditions alone (no target) must NOT be the unit ideal
path = 'swarm/M25/runs/axs0_L%d.ms' % A.L
vs = write_msolve(path, E, list(E.conditions), p)
rc, dt, txt = run_msolve(path, timeout=600)
tail = txt.strip().replace('\n', ' ')
unit = tail.endswith('[1]:') and 'length of basis:      1 element' in tail
i0 = tail.find('length of basis')
print('   conditions alone: %s (rc %d, %.1fs, %d vars)' % ('UNIT IDEAL (the statements below are then vacuous)' if unit else 'consistent, ' + tail[i0:i0 + 40].strip(), rc, dt, len(vs)), flush=True)
os.remove(path)
for nm, tgt in (("s'(x0)", s1x4), ('U_re(x0)', Ure), ('U_im(x0)', Uim)):
    cl = list(E.conditions) + [(0, tgt * tt - 1)]
    path = 'swarm/M25/runs/axs0_L%d.ms' % A.L
    vs = write_msolve(path, E, cl, p)
    rc, dt, txt = run_msolve(path, timeout=600)
    tail = txt.strip().replace('\n', ' ')
    print('   %s in the radical: %s (%.1fs, %d vars)' % (nm, 'YES [1]' if tail.endswith('[1]:') and 'length of basis:      1 element' in tail else 'NO (basis ' + tail[tail.find('length of basis'):tail.find('length of basis') + 40] + ')', dt, len(vs)), flush=True)
    os.remove(path)
