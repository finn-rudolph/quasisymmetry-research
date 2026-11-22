"""M69 prior-art test, part 1 (U13 / I25(a)): denominators of fixed-support stage-11 line certificates on lines off
X38's plane h0 = 3, for the column orders degasc, degasc_rev, degasc_r7; pairwise gcds, each common root assigned to
the candidate loci of m69util (quadric Fq, cubic Fc, its mirror Fc', the recorded planes).

Two modes:
  rebind : X38's own square sections (support learned at h0 = 3 on (3, -7 + 2t, 2 + 11t); pivots chosen there),
           re-specialised to the new line (X38's probe.rebind: same pivot unknowns and pivot rows, never reselected).
           Same sections as the ones whose plane restrictions A, C share X38's conic.
  fresh  : what a new plane campaign would do: learn the support at a random point of the new line (Singular lift,
           wp(2,1,3,2,5,1) as X38), then choose pivots on the line with each order.
Every certificate is checked by X38's full-identity verifier (all coefficient rows, exact products); a square section
whose solution is not a certificate off h0 = 3 is reported as such (its denominator is still the section's).

usage: python swarm/M69/prior/line_certs.py MODE P LABEL H G S N WORKDIR
  H, G, S affine pairs b,c (value b + c t); X38's core11 at P (2147483647: work/core11.pkl, 2147483629: core11_p2.pkl)
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)
"""
import os, sys, time, json
from argparse import Namespace as NS
sys.path.insert(0, 'swarm/X38')
sys.path.insert(0, 'swarm/M69/prior')
import probe
from m69util import load_den, report_gcd

mode, P, label, H, G, S, N, work = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], \
    sys.argv[6], int(sys.argv[7]), sys.argv[8]
os.makedirs(work, exist_ok=True)
OUT = 'swarm/M69/prior'
core = {2147483647: 'swarm/X38/work/core11.pkl', 2147483629: 'swarm/X38/work/core11_p2.pkl'}[P]
X38ST = {2147483647: {'degasc': 'swarm/X38/work/l11_best_degasc.st', 'degasc_rev': 'swarm/X38/work/l11_best_degasc_rev.st',
                      'degasc_r7': 'swarm/X38/work/l11_third.st'},
         2147483629: {'degasc': 'swarm/X38/work/l11_p2_degasc.st', 'degasc_rev': 'swarm/X38/work/l11_p2_degasc_rev.st'}}[P]
probe.cl.PRIMES = [P]
t0 = time.time()
sysf = os.path.join(work, '%s.json' % label)
print('M69 line_certs', mode, 'P', P, 'line', label, (H, G, S), 'N', N, time.strftime('%Y-%m-%d %H:%M'), flush=True)
probe.convert(NS(core=core, output=sysf, h=H, g=G, s=S))
print('[%.0fs] converted' % (time.time() - t0), flush=True)
if mode == 'fresh':
    supp = os.path.join(work, '%s.supp' % label)
    probe.support(NS(system=sysf, support=supp, prime=P, weights='2,1,3,2,5,1', weighted=True, polyorder='nat',
                     seed=1, seconds=600))
    print('[%.0fs] support learned' % (time.time() - t0), flush=True)
dens = {}
for order in ('degasc', 'degasc_r7', 'degasc_rev'):
    st = os.path.join(work, '%s_%s.st' % (label, order))
    if mode == 'rebind':
        if order not in X38ST:
            continue
        probe.rebind(NS(structure=X38ST[order], system=sysf, output=st))
    else:
        probe.cl.struct(sysf, supp, st, order)
    pre = os.path.join(work, '%s_%s_ser' % (label, order))
    probe.cl.series(sysf, st, pre, 0, 1, N, 2)
    ser = '%s_%d.npz' % (pre, P)
    D = os.path.join(OUT, 'D_%s_%s_%s.txt' % (mode, label, order))
    try:
        probe.degree(NS(series=ser, save=D, tails=True, factor=False, margin=20))
    except AssertionError as e:
        print('DEGREE FAILED', order, e, flush=True)
        continue
    try:
        probe.verify(NS(system=sysf, structure=st, series=ser, denominator=D, fault=False))
        print('VERIFY', order, 'certificate', flush=True)
    except AssertionError as e:
        print('VERIFY', order, 'NOT a certificate on this line (square-section denominator only):', e, flush=True)
    dens[order] = load_den(D, P)
    os.remove(ser)
    print('[%.0fs] %s done' % (time.time() - t0, order), flush=True)
line = [tuple(int(x) for x in a.split(',')) for a in (H, G, S)]
names = list(dens)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        report_gcd('%s, %s' % (names[i], names[j]), dens[names[i]], dens[names[j]], line, P)
print('[%.0fs] END' % (time.time() - t0), flush=True)
