# Last updated 2026-11-23 02:05 by M75 (Claude Fable 5.2)
"""M75 route 1: the v_s0 = 0 half on X41's chart, scaled (m75lib): unknowns A_n, U (random normalisation c.U = 1), r, z
and the chart guard w*z*delta(r) = 1; msolve mod p. [1]: no kernel with v_s0 = 0 at any background over any (h0, g0)
of the chart D != 0 (mod p, CLAIM). usage: iiscaled.py Lmax p seed [timeout] [r=.. z=.. chart=j]   (chart=j: U_i = 0 for i < j, U_j = 1; the three charts
cover every kernel vector; without it a random normalisation c.U = 1); p = 0: Singular std over Q (exact)"""
import sys, os, random, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import m75lib
from qslib import msolve
Lmax, p, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 800
kv = dict(x.split('=') for x in sys.argv[5:])
chart = int(kv.pop('chart', 0))      # 0: random normalisation; j = 1, 2, 3: U_i = 0 for i < j, U_j = 1
fix = {k: Fraction(v) for k, v in kv.items()}
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
par, rows = m75lib.load(Lmax)
S = m75lib.SNAMES
srows = []; seen = set(); used = set()
for st, lab, row in rows:
    W, sr = m75lib.scale_row(par, row)
    key = str(sorted((c, sorted(f.items())) for c, f in sr.items()))
    if key in seen: continue
    seen.add(key); srows.append(sr)
    for f in sr.values():
        for mon in f: used |= {S[i] for i, k in enumerate(mon) if k}
base = [n for n in ['A7', 'A6', 'A5', 'A4', 'A3', 'A2'] if n in used]
names = ['U1', 'U2', 'U3'] + base + [n for n in ['z', 'r'] if n not in fix] + ['w']
def mk(f, ucol=None):
    out = {}
    for mon, co in f.items():
        ex = [0] * len(names); c = co
        for i, k in enumerate(mon):
            if not k: continue
            if S[i] in fix: c *= fix[S[i]] ** k
            else: ex[names.index(S[i])] += k
        if ucol is not None: ex[ucol] += 1
        out[tuple(ex)] = out.get(tuple(ex), 0) + c
    return out
P = []
for sr in srows:
    poly = {}
    for j, c in enumerate(m75lib.UCOLS):
        for k, v in mk(sr.get(c, {}), j).items(): poly[k] = poly.get(k, 0) + v
    poly = {k: v for k, v in poly.items() if v != 0}
    if poly: P.append(poly)
rnd = random.Random(seed)
if chart:
    for j in range(chart - 1):
        ex = [0] * len(names); ex[j] = 1; P.append({tuple(ex): Fraction(1)})
    ex = [0] * len(names); ex[chart - 1] = 1; P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
else:
    norm = {tuple([0] * len(names)): Fraction(-1)}
    for j in range(3):
        ex = [0] * len(names); ex[j] = 1; norm[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
    P.append(norm)
# guard: w * z * r (r+8)(r+16)(r-2)(r-8) = 1
import sympy as sp
r, z = sp.symbols('r z')
G = sp.Poly(sp.expand(z * r * (r + 8) * (r + 16) * (r - 2) * (r - 8)), r, z)
guard = {tuple([0] * len(names)): Fraction(-1)}
gval = {}
for (er, ez), co in G.terms():
    ex = [0] * len(names); c = Fraction(int(co))
    if 'r' in fix: c *= fix['r'] ** er
    else: ex[names.index('r')] = er
    if 'z' in fix: c *= fix['z'] ** ez
    else: ex[names.index('z')] = ez
    ex[names.index('w')] = 1
    gval[tuple(ex)] = gval.get(tuple(ex), 0) + c
guard.update(gval)
P.append(guard)
path = '%s/iiscaled_L%d_p%d_s%d_c%d_%s.ms' % (SCR, Lmax, p, seed, chart, '_'.join('%s%s' % (k, str(v).replace('/', 'o')) for k, v in fix.items()))
if p == 0:                                   # Singular std over Q (exact); use chart=j
    assert chart, 'over Q use chart=j'
    ans, secs = m75lib.run_singular(names, P, timeout, 'iiscaled_L%d_c%d_%s' % (Lmax, chart, '_'.join('%s%s' % (k, str(v).replace('/', 'o')) for k, v in fix.items())))
    print('iiscaled Lmax=%d OVER Q (Singular std) chart=%d fix=%s: %d distinct rows, unknowns %s: %.1fs: %s' % (
        Lmax, chart, {k: str(v) for k, v in fix.items()}, len(srows), names, secs, ans), flush=True)
    sys.exit(0)
info = msolve.write_input(path, P, p, names)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=int(os.environ.get('M75_THREADS', '2')))
a = run.answer
print('iiscaled Lmax=%d p=%d seed=%d chart=%d fix=%s: %d distinct rows, unknowns %s: %.1fs, maxrss %s kB: %s' % (
    Lmax, p, seed, chart, {k: str(v) for k, v in fix.items()}, len(srows), names, run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason) if not a.ok else 'not unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))), flush=True)
if a.ok and not a.is_unit:
    for b in a.basis[:6]: print('   ', str(b)[:300])
