# Last updated 2026-11-23 03:35 by M75 (Claude Fable 5.2)
"""M75 route 1: two-way line census of the v_s0 = 0 half on X41's chart, mod p. For every r0 in F_p (off the guard
values) the line r = r0 with z UNKNOWN, and for every z0 in F_p^* the line z = z0 with r UNKNOWN: the scaled rows of
stage <= Lrows with U1 = 1 (kernel vectors with U1 = 0 are excluded on the whole chart by iiscaled.py chart=2, 3) and
the chart guard, msolve mod p. All [1]: over F_p-bar no kernel over any chart point (r, z) with r in F_p or z in F_p;
in particular the failure set (mod p) contains no curve, only possibly isolated points with both coordinates outside
F_p. CLAIM level. usage: linecensus.py p Lrows dir [timeout] [lo hi]    dir: r (lines r = r0) or z (lines z = z0)"""
import sys, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import m75lib
from qslib import msolve
p, Lrows, direction = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 60
lo, hi = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, p)
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
S = m75lib.SNAMES
par, rows = m75lib.load(Lrows)
srows = []; seen = set(); used = set()
for st, lab, row in rows:
    W, sr = m75lib.scale_row(par, row)
    key = str(sorted((c, sorted(f.items())) for c, f in sr.items()))
    if key in seen: continue
    seen.add(key); srows.append(sr)
    for f in sr.values():
        for mon in f: used |= {S[i] for i, k in enumerate(mon) if k}
base = [n for n in ['A7', 'A6', 'A5', 'A4', 'A3', 'A2'] if n in used]
free = 'z' if direction == 'r' else 'r'
names = ['U2', 'U3'] + base + [free, 'w']
t0 = time.time(); res = {'[1]': 0, 'hit': [], 'noans': [], 'guard': 0}
for v in range(lo, hi):
    if direction == 'r' and (v % p) in (0, (-8) % p, (-16) % p, 2, 8): res['guard'] += 1; continue
    if direction == 'z' and v % p == 0: res['guard'] += 1; continue
    fix = {direction: v}
    P = []
    for sr in srows:
        poly = {}
        for j, c in enumerate(m75lib.UCOLS):
            for mon, co in sr.get(c, {}).items():
                ex = [0] * len(names); cc = co
                for i, k in enumerate(mon):
                    if not k: continue
                    if S[i] in fix: cc *= pow(fix[S[i]], k, p)
                    else: ex[names.index(S[i])] += k
                if j: ex[j - 1] += 1                       # U1 = 1
                poly[tuple(ex)] = poly.get(tuple(ex), 0) + cc
        poly = {k: x for k, x in poly.items() if x != 0}
        if poly: P.append(poly)
    # guard: w * z * r (r+8)(r+16)(r-2)(r-8) = 1
    g = {tuple([0] * len(names)): Fraction(-1)}
    if direction == 'r':
        c = v * (v + 8) * (v + 16) * (v - 2) * (v - 8) % p
        ex = [0] * len(names); ex[names.index('z')] = 1; ex[names.index('w')] = 1; g[tuple(ex)] = Fraction(c)
    else:
        for k, co in ((5, 1), (4, 14), (3, -96), (2, -896), (1, 2048)):        # r (r+8)(r+16)(r-2)(r-8)
            ex = [0] * len(names); ex[names.index('r')] = k; ex[names.index('w')] = 1; g[tuple(ex)] = Fraction(co * v)
    P.append(g)
    path = '%s/linecensus_p%d_%s.ms' % (SCR, p, direction)
    msolve.write_input(path, P, p, names)
    a = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=1).answer
    if not a.ok: res['noans'].append(v)
    elif a.is_unit: res['[1]'] += 1
    else: res['hit'].append(v); print('HIT %s = %d: not unit, %d basis elements' % (direction, v, len(a.basis)), flush=True)
print('linecensus p=%d rows of stage <= %d, lines %s = c for c in [%d, %d), U1 = 1, %s unknown: %d [1], %d not unit %s, %d no answer %s, %d guard values skipped; %.0fs' % (
    p, Lrows, direction, lo, hi, free, res['[1]'], len(res['hit']), res['hit'][:20], len(res['noans']), res['noans'][:20], res['guard'], time.time() - t0))
