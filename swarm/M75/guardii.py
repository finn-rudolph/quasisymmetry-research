# Last updated 2026-11-23 02:13 by M75 (Claude Fable 5.2)
"""M75 route 1 on the strata outside X41's chart: kernel vectors of the RAW J_L (qexp's linearisation along L,
swarm/X41/prior/runs/J_L<L>.json.gz; no reduction of X41 used) with v_s0 = 0 over a whole line of the (h0, g0)-plane:
  line c    : (h0, g0) = (tau, c*tau), tau != 0        (c = -16, -8, 2, 8: the guard lines of X41's chart; any c works)
  line h0   : (h0, g0) = (0, tau), tau != 0, modulo the top tail: the column ni_(L-3) removed as well
Unknowns: a_n, v (random normalisation c.v = 1), tau, and w with w*tau = 1. msolve mod p. [1]: J_L restricted to
s0 = 0 is injective at every background over every point of the punctured line (mod p; CLAIM).
usage: guardii.py L p seed line [maxstage] [timeout] [keeptail]"""
import sys, os, random
from fractions import Fraction
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/X41/prior')
from qslib import msolve
import jrank
L, p, seed, line = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
maxstage = int(sys.argv[5]) if len(sys.argv) > 5 else L
timeout = float(sys.argv[6]) if len(sys.argv) > 6 else 600
keeptail = len(sys.argv) > 7
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
par, cols, rows = jrank.load(L)
rows = [r for r in rows if r[0] <= maxstage]
drop = {'s0'}
if line == 'h0' and not keeptail: drop.add('ni%d' % (maxstage - 3))
cols = [c for c in cols if c not in drop and any(c in r for st, lab, r in rows)]
avars = par[2:]
used = set()
for st, lab, r in rows:
    for v in cols:
        for e, c in r.get(v, []): used |= {avars[i] for i, k in enumerate(e[2:]) if k}
av = [a for a in avars if a in used]
names = ['v_' + c for c in cols] + av[::-1] + ['tau', 'w']
P = []
for st, lab, r in rows:
    d = {}
    for j, v in enumerate(cols):
        for e, c in r.get(v, []):
            ex = [0] * len(names)
            if line == 'h0':
                if e[0]: continue
                cc = c; ex[names.index('tau')] = e[1]
            else:
                cc = c * Fraction(line) ** e[1]; ex[names.index('tau')] = e[0] + e[1]
            for i, k in enumerate(e[2:]):
                if k: ex[names.index(avars[i])] = k
            ex[j] = 1
            d[tuple(ex)] = d.get(tuple(ex), 0) + cc
    d = {k: x for k, x in d.items() if x != 0}
    if d: P.append(d)
rnd = random.Random(seed)
norm = {tuple([0] * len(names)): Fraction(-1)}
for j in range(len(cols)):
    ex = [0] * len(names); ex[j] = 1; norm[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
P.append(norm)
ex = [0] * len(names); ex[names.index('tau')] = 1; ex[names.index('w')] = 1
P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
path = '%s/guardii_L%d_p%d_s%d_%s_st%d.ms' % (SCR, L, p, seed, line.replace('-', 'm'), maxstage)
info = msolve.write_input(path, P, p, names)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=2)
a = run.answer
print('guardii L=%d maxstage=%d p=%d seed=%d line %s%s: %d rows, %d normal columns (dropped %s), a %s: %.1fs, maxrss %s kB: %s' % (
    L, maxstage, p, seed, 'h0=0' if line == 'h0' else 'g0=%s*h0' % line, ' (tail kept)' if keeptail else '', len(P) - 2, len(cols), sorted(drop), av,
    run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason) if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))), flush=True)
if a.ok and not a.is_unit:
    for b in a.basis[:5]: print('   ', str(b)[:300])
