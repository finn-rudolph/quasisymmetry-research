# Last updated 2026-11-23 03:58 by M75 (Claude Fable 5.2)
"""M75 route 1 on X41's chart: the LINEARISED kernel system as an msolve problem. Unknowns: the monomial unknowns Y_k
(= (monomial in A3..A7) * U_m, treated as independent variables), b = (A2, z, r), and w (chart guard). Equations:
N(b) Y = 0 (the 51 rows of stage <= 11, linear in Y), Y_(U_m) = 1 for the chosen m, w z delta(r) = 1.
A kernel vector with U_m != 0 at any background gives a solution, so [1] means: no kernel vector with U_m != 0 over
any point of the chart (mod p). (Stronger than needed: it asks rank N(b) - rank N_hi(b) = 3 in the direction U_m.)
usage: maclin.py Lmax p m [timeout] [threads] [r=..] [z=..]     (r, z integers; p = 0: Singular std over Q, exact)"""
import sys
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import mac, m75lib
from qslib import msolve
Lmax, p, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rest = [x for x in sys.argv[4:] if '=' not in x]
fix = {k: int(v) for k, v in (x.split('=') for x in sys.argv[4:] if '=' in x)}
timeout = float(rest[0]) if rest else 600
threads = int(rest[1]) if len(rest) > 1 else 2
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
c3, order, N = mac.build(Lmax)
S = m75lib.SNAMES
yname = lambda k: 'y' + ''.join('%s%d' % (S[3 + i].lower(), e) for i, e in enumerate(k[0]) if e) + 'u%d' % (k[1] + 1)
ys = [yname(k) for k in reversed(order)]
bn = [n for n in ['A2', 'z', 'r'] if n not in fix]
names = ys + bn + ['w']
P = []
for st, lab, row in N:
    q = {}
    for k, f in row.items():
        for mon, co in f.to_dict().items():
            ex = [0] * len(names); c = Fraction(int(co.p), int(co.q))
            for v, e in zip(['r', 'z', 'A2'], mon):
                e = int(e)
                if not e: continue
                if v in fix: c *= fix[v] ** e
                else: ex[names.index(v)] = e
            ex[names.index(yname(k))] = 1
            q[tuple(ex)] = q.get(tuple(ex), 0) + c
    q = {a: b for a, b in q.items() if b != 0}
    if q: P.append(q)
uk = [k for k in order if not any(k[0])][m - 1]
ex = [0] * len(names); ex[names.index(yname(uk))] = 1
P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
g = {tuple([0] * len(names)): Fraction(-1)}
rv = fix.get('r'); zv = fix.get('z')
for k, co in ((5, 1), (4, 14), (3, -96), (2, -896), (1, 2048)):
    ex = [0] * len(names); c = Fraction(co)
    if rv is None: ex[names.index('r')] = k
    else: c *= rv ** k
    if zv is None: ex[names.index('z')] = 1
    else: c *= zv
    ex[names.index('w')] = 1
    g[tuple(ex)] = g.get(tuple(ex), 0) + c
P.append(g)
path = '%s/maclin_L%d_p%d_m%d_%s.ms' % (SCR, Lmax, p, m, '_'.join('%s%d' % kv for kv in fix.items()))
if p == 0:                                   # Singular std over Q (exact)
    ans, secs = m75lib.run_singular(names, P, timeout, 'maclin_L%d_m%d_%s' % (Lmax, m, '_'.join('%s%d' % kv for kv in fix.items())))
    print('maclin Lmax=%d OVER Q (Singular std) U%d=1 fix=%s: %d rows, %d monomial unknowns + %s + w: %.1fs: %s' % (Lmax, m, fix, len(P) - 2, len(ys), bn, secs, ans), flush=True)
    sys.exit(0)
msolve.write_input(path, P, p, names)
import os
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, max_pairs=int(os.environ.get('M75_PAIRS', '0')))
a = run.answer
print('maclin Lmax=%d p=%d U%d=1 fix=%s: %d rows, %d monomial unknowns + %s + w: %.1fs, maxrss %s kB: %s' % (
    Lmax, p, m, fix, len(P) - 2, len(ys), bn, run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason)[:50] if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))), flush=True)
if a.ok and not a.is_unit:
    for b in a.basis[:5]: print('   ', str(b)[:300])
