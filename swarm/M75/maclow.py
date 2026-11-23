# Last updated 2026-11-23 02:45 by M75 (Claude Fable 5.2)
"""M75 route 1 on X41's chart: msolve on the echelon rows of macred.py (runs/macred_L<Lmax>.json; every row is a
Q[r, z, A2]-combination of the reduced rows of the v_s0 = 0 kernel system, so a common zero of the reduced rows is a
common zero of the echelon rows: [1] for ANY subset of echelon rows proves that there is no kernel).
Unknowns: U (chart=j: U_i = 0 for i < j, U_j = 1; chart=0: random normalisation), the backgrounds that occur, z, r, and
w with w z delta(r) = 1. usage: maclow.py Lmax p rows [timeout] [chart=j] [seed=s] [r=..] [z=..] [threads=t]
  rows: 'all' or a comma list of echelon row numbers (1 = first printed by macred.py, i.e. the highest pivot) or
  'low:k' (the last k rows)."""
import sys, json, random, re
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import m75lib
from qslib import msolve
Lmax, p, sel = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
timeout = float(sys.argv[4]) if len(sys.argv) > 4 and '=' not in sys.argv[4] else 600
kv = dict(x.split('=') for x in sys.argv[4:] if '=' in x)
chart = int(kv.pop('chart', 0)); seed = int(kv.pop('seed', 1)); threads = int(kv.pop('threads', 2))
fix = {k: Fraction(v) for k, v in kv.items()}
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
d = json.load(open('swarm/M75/runs/macred_L%d.json' % Lmax))
R = d['rows']
if sel == 'all': idx = list(range(len(R)))
elif sel.startswith('low:'): idx = list(range(len(R) - int(sel[4:]), len(R)))
else: idx = [int(x) - 1 for x in sel.split(',')]
B = ['r', 'z', 'A2']
def colmon(name):
    """'A3^1*A4^1*U2' -> ({'A3': 1, 'A4': 1}, 2)"""
    parts = name.split('*'); u = int(parts[-1][1:]); e = {}
    for q in parts[:-1]:
        if q == '1': continue
        n, k = q.split('^'); e[n] = int(k)
    return e, u
used = set()
for i in idx:
    for name in R[i]: used |= set(colmon(name)[0])
A = [n for n in ['A7', 'A6', 'A5', 'A4', 'A3'] if n in used] + ['A2']
names = ['U1', 'U2', 'U3'] + A + [n for n in ['z', 'r'] if n not in fix] + ['w']
P = []
for i in idx:
    q = {}
    for name, s in R[i].items():
        e, u = colmon(name)
        for mon, co in m75lib.parse(s, B).items():
            ex = [0] * len(names); c = co
            for b, k in zip(B, mon):
                if not k: continue
                if b in fix: c *= fix[b] ** k
                else: ex[names.index(b)] += k
            for n, k in e.items(): ex[names.index(n)] += k
            ex[u - 1] += 1
            q[tuple(ex)] = q.get(tuple(ex), 0) + c
    q = {a: b for a, b in q.items() if b != 0}
    if q: P.append(q)
neq = len(P)
if chart:
    for j in range(chart - 1):
        ex = [0] * len(names); ex[j] = 1; P.append({tuple(ex): Fraction(1)})
    ex = [0] * len(names); ex[chart - 1] = 1; P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
else:
    rnd = random.Random(seed); norm = {tuple([0] * len(names)): Fraction(-1)}
    for j in range(3):
        ex = [0] * len(names); ex[j] = 1; norm[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
    P.append(norm)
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
path = '%s/maclow_L%d_p%d_%s_c%d_s%d_%s.ms' % (SCR, Lmax, p, sel.replace(',', '_').replace(':', ''), chart, seed, '_'.join('%s%s' % (a, str(b).replace('/', 'o')) for a, b in fix.items()))
msolve.write_input(path, P, p, names)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads)
a = run.answer
print('maclow Lmax=%d p=%d rows %s (%d echelon rows of %d) chart=%d seed=%d fix=%s: unknowns %s: %.1fs, maxrss %s kB: %s' % (
    Lmax, p, sel, neq, len(R), chart, seed, {a_: str(b) for a_, b in fix.items()}, names, run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason) if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))), flush=True)
if a.ok and not a.is_unit:
    for b in a.basis[:6]: print('   ', str(b)[:300])
