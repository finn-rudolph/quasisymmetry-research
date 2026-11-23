# Last updated 2026-11-23 02:15 by M75 (Claude Fable 5.2)
"""M75 route 1 on the five lines outside X41's chart, from X41's guarded line reductions
(swarm/X41/runs/guard11_<line>.json.gz: (h0, g0) = (tau, c tau) or (0, tau); the high normals eliminated by pivots that
are rational multiples of powers of tau; the row operations are linear in ALL columns, s0 included, so dropping the
s0 column gives the homogeneous system for kernels with v_s0 = 0). Unknowns: the remaining normal columns u (random
normalisation), the backgrounds, tau, w (w tau = 1). On h0 = 0 the free column ni8 is the tail (-8 e_s7 + e_ni8 after
back-substitution); it does not occur in the residual rows, so the residual system is the statement modulo the tail.
usage: guardii2.py line p seed [maxstage] [timeout] [chart]     line in g_m16, g_m8, g_2, g_8, hzero
  p = 0: Singular std over Q (exact) instead of msolve; chart = j (1-based, in the order of the u printed): u_i = 0
  for i < j, u_j = 1, instead of the random normalisation (all charts together cover every kernel vector)."""
import sys, gzip, json, random
from fractions import Fraction
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/M75')
from qslib import msolve
import m75lib
line, p, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
maxstage = int(sys.argv[4]) if len(sys.argv) > 4 else 11
timeout = float(sys.argv[5]) if len(sys.argv) > 5 else 600
chart = int(sys.argv[6]) if len(sys.argv) > 6 else 0
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
d = json.loads(gzip.open('swarm/X41/runs/guard11_%s.json.gz' % line).read())
par = d['par']
res = [r for r in d['residual'] if r['st'] <= maxstage]
ucols = sorted(set(c for r in res for c in r['r'] if c != 's0'))
piv = [v for v, e in d['pivots']]
rows = [{c: m75lib.parse(r['r'][c], par) for c in ucols if c in r['r']} for r in res]
used = set()
for row in rows:
    for f in row.values():
        for mon in f: used |= {par[i] for i, k in enumerate(mon) if k}
base = [n for n in par if n in used and n != 'tau']
names = ['u_' + c for c in ucols] + base[::-1] + ['tau', 'w']
P = []; seen = set()
for row in rows:
    q = {}
    for j, c in enumerate(ucols):
        for mon, co in row.get(c, {}).items():
            ex = [0] * len(names)
            for i, k in enumerate(mon):
                if k: ex[names.index(par[i])] = k
            ex[j] = 1
            q[tuple(ex)] = q.get(tuple(ex), 0) + co
    q = {k: v for k, v in q.items() if v != 0}
    key = str(sorted(q.items()))
    if q and key not in seen: seen.add(key); P.append(q)
rnd = random.Random(seed)
if chart:
    for j in range(chart - 1):
        ex = [0] * len(names); ex[j] = 1; P.append({tuple(ex): Fraction(1)})
    ex = [0] * len(names); ex[chart - 1] = 1; P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
else:
    norm = {tuple([0] * len(names)): Fraction(-1)}
    for j in range(len(ucols)):
        ex = [0] * len(names); ex[j] = 1; norm[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
    P.append(norm)
ex = [0] * len(names); ex[names.index('tau')] = 1; ex[names.index('w')] = 1
P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
path = '%s/guardii2_%s_p%d_s%d_st%d.ms' % (SCR, line, p, seed, maxstage)
if p == 0:
    assert chart, 'over Q use the charts'
    ans, secs = m75lib.run_singular(names, P, timeout, 'guardii2_%s_c%d_st%d' % (line, chart, maxstage))
    print('guardii2 line %s (%s) maxstage=%d OVER Q (Singular std) chart u_%s = 1 (earlier u = 0): %d pivots; residual rows in u = %s; free columns %s; a %s: %.1fs: %s' % (
        line, d['parameterization'], maxstage, ucols[chart - 1], len(piv), ucols, d.get('free_after_elimination'), base, secs, ans), flush=True)
    sys.exit(0)
msolve.write_input(path, P, p, names)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=2)
a = run.answer
print('guardii2 line %s (%s) maxstage=%d p=%d seed=%d: %d pivots %s; %d distinct residual rows in u = %s; free columns %s; a %s: %.1fs, maxrss %s kB: %s' % (
    line, d['parameterization'], maxstage, p, seed, len(piv), piv, len(P) - 2, ucols, d.get('free_after_elimination'), base, run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason) if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))), flush=True)
if a.ok and not a.is_unit:
    for b in a.basis[:5]: print('   ', str(b)[:300])
