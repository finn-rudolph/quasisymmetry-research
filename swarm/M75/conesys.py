# Last updated 2026-11-23 02:10 by M75 (Claude Fable 5.2)
"""M75 route 2: leading system at infinity of the normalized resonance rows (X41's scaled affine model, v_s0 = 1,
unknowns S, R2, R3, A, B; parameters r, z) for one weight vector w >= 0 on (S, R2, R3, A, B).
System: in_w(f_i) = 0 for all rows, coordinates with w_j > 0 in the torus (Rabinowitsch), coordinates with w_j = 0
free, chart guard z*delta(r) != 0; r and z are UNKNOWNS, and the first basis elements free of S..B (elimination order)
give the parameter locus over which the leading system has a solution. msolve mod p (CLAIM level).
usage: conesys.py L p w1 w2 w3 w4 w5 [timeout] [r=.. z=..]"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import r2lib
from qslib import msolve
L, p = int(sys.argv[1]), int(sys.argv[2])
w = tuple(int(x) for x in sys.argv[3:8])
rest = sys.argv[8:]
timeout = float(rest[0]) if rest and '=' not in rest[0] else 300
fix = {k: Fraction(v) for k, v in (x.split('=') for x in rest if '=' in x)}
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
rows = r2lib.load(L)
N = r2lib.NAMES
inis = []
for lab, f in rows:
    top, g = r2lib.initial(f, w)
    # divide by the monomial gcd in the torus variables
    for j in range(5):
        if w[j] > 0:
            m0 = min(m[j] for m in g)
            if m0: g = {m[:j] + (m[j] - m0,) + m[j + 1:]: c for m, c in g.items()}
    inis.append(g)
used = set()
for g in inis:
    for m in g: used |= {N[i] for i, k in enumerate(m) if k}
xs = [n for n in N[:5] if n in used]
names = xs + ['t', 'w'] + [n for n in ['z', 'r'] if n not in fix]
def mk(f):
    out = {}
    for mon, co in f.items():
        ex = [0] * len(names); c = co
        for i, k in enumerate(mon):
            if not k: continue
            if N[i] in fix: c *= fix[N[i]] ** k
            else: ex[names.index(N[i])] += k
        out[tuple(ex)] = out.get(tuple(ex), 0) + c
    return {k: v for k, v in out.items() if v != 0}
P = []; seen = set()
for g in inis:
    q = mk(g)
    key = str(sorted(q.items()))
    if q and key not in seen: seen.add(key); P.append(q)
# torus: t * prod(x_j, w_j > 0 and x_j used) = 1
ex = [0] * len(names)
for j in range(5):
    if w[j] > 0 and N[j] in xs: ex[names.index(N[j])] = 1
ex[names.index('t')] = 1
P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
import sympy as sp
r, z = sp.symbols('r z')
G = sp.Poly(sp.expand(z * r * (r + 8) * (r + 16) * (r - 2) * (r - 8)), r, z)
guard = {}
for (er, ez), co in G.terms():
    ex = [0] * len(names); c = Fraction(int(co))
    if 'r' in fix: c *= fix['r'] ** er
    else: ex[names.index('r')] = er
    if 'z' in fix: c *= fix['z'] ** ez
    else: ex[names.index('z')] = ez
    ex[names.index('w')] = 1
    guard[tuple(ex)] = guard.get(tuple(ex), 0) + c
guard[tuple([0] * len(names))] = Fraction(-1)
P.append(guard)
tag = 'cone_L%d_p%d_%s_%s' % (L, p, ''.join(map(str, w)), '_'.join('%s%s' % (k, str(v).replace('/', 'o')) for k, v in fix.items()))
path = '%s/%s.ms' % (SCR, tag)
info = msolve.write_input(path, P, p, names, keep_unused=True)
nel = len(xs) + 2
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=2, elim=nel)
a = run.answer
if not a.ok: res = 'NO ANSWER ' + str(a.reason)
elif a.is_unit: res = '[1]'
else: res = 'NOT unit, %d basis elements' % len(a.basis)
print('cone w=%s L=%d p=%d fix=%s: %d distinct initial forms in %s (monomial ones: %d): %.1fs, maxrss %s kB: %s' % (
    w, L, p, {k: str(v) for k, v in fix.items()}, len(P) - 2, xs, sum(1 for q in P[:-2] if len(set(k[:len(xs)] for k in q)) == 1),
    run.seconds, run.max_rss_kb, res), flush=True)
if a.ok and not a.is_unit:
    el = a.elimination_ideal()
    print('  elimination ideal in (z, r): %d generators' % len(el))
    for b in el[:6]: print('   ', str(b)[:400])
    if not el:
        for b in a.basis[:6]: print('    basis:', str(b)[:300])
