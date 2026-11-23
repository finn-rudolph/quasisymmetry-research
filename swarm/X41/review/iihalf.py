# Referee of X41 (Claude Opus 5.5), 2026-11-23: the (ii)-half of J for ALL (h0, g0) on X41's chart D != 0.
# Kernel vectors of J_L with v_s0 = 0: on D = h g (g+8h)(g+16h)(g-2h)(g-8h) != 0, X41's guarded reduction
# (runs/reduced_L11.json.gz, pivots a-free, guards checked in guard_factors.txt) leaves the HOMOGENEOUS system
# A_L(h, g, a) u = 0 in u = (v_s1, v_nr2, v_nr3) (the s0 column dropped); the eliminated high normals are then forced
# to 0 by the a-free pivots. msolve mod p with h0, g0, the a's and u ALL unknown, a random normalisation c.u = 1 and
# the chart guard D*w = 1: [1] means J_L restricted to s0 = 0 is injective at every a over every (h0, g0) with D != 0.
# usage: iihalf.py Lmax p scratch [noguard]
import gzip, json, sys, random, re
from fractions import Fraction
sys.path.insert(0, '.')
from qslib import msolve
Lmax, p, scratch = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
noguard = len(sys.argv) > 4
d = json.loads(gzip.open('swarm/X41/runs/reduced_L11.json.gz').read())
par = d['par']
rows = [r for r in d['residual'] if r['st'] <= Lmax]
used = set()
TERM = re.compile(r'([+-]?)\s*([^+-]+)')
def parse(s):
    out = {}
    s = s.replace(' ', '')
    for sign, body in TERM.findall(s):
        co = Fraction(-1 if sign == '-' else 1); mon = [0] * len(par)
        for fac in body.split('*'):
            if '^' in fac: nm, pw = fac.split('^'); pw = int(pw)
            else: nm, pw = fac, 1
            if nm in par: mon[par.index(nm)] += pw
            else: co *= Fraction(nm)
        out[tuple(mon)] = out.get(tuple(mon), 0) + co
    return out
U = ['s1v', 'nr2', 'nr3']
P = []
for r in rows:
    for c in U:
        if c in r['r']:
            for mon in parse(r['r'][c]):
                used |= {par[i] for i, k in enumerate(mon) if k}
avs = [a for a in par if a in used]
names = avs + ['u1', 'u2', 'u3'] + ([] if noguard else ['w'])
for r in rows:
    poly = {}
    for j, c in enumerate(U):
        if c not in r['r']: continue
        for mon, co in parse(r['r'][c]).items():
            ex = [0] * len(names)
            for i, k in enumerate(mon):
                if k: ex[names.index(par[i])] = k
            ex[names.index('u%d' % (j + 1))] = 1
            poly[tuple(ex)] = poly.get(tuple(ex), 0) + co
    poly = {k: v for k, v in poly.items() if v}
    if poly: P.append(poly)
rnd = random.Random(7)
norm = {tuple([0] * len(names)): Fraction(-1)}
for j in range(3):
    ex = [0] * len(names); ex[names.index('u%d' % (j + 1))] = 1; norm[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
P.append(norm)
if not noguard:
    import sympy as sp
    h, g = sp.symbols('h0 g0')
    D = sp.Poly(sp.expand(h * g * (g + 8 * h) * (g + 16 * h) * (g - 2 * h) * (g - 8 * h)), h, g)
    guard = {tuple([0] * len(names)): Fraction(-1)}
    for (eh, eg), co in D.terms():
        ex = [0] * len(names); ex[names.index('h0')] = eh; ex[names.index('g0')] = eg; ex[names.index('w')] = 1
        guard[tuple(ex)] = Fraction(int(co))
    P.append(guard)
path = '%s/iihalf_L%d_p%d%s.ms' % (scratch, Lmax, p, '_noguard' if noguard else '')
info = msolve.write_input(path, P, p, names)
run = msolve.run_msolve(path, timeout=3000, mode='g2', threads=1)
a = run.answer
print('Lmax=%d p=%d rows %d unknowns %s guard %s: %.1fs, maxrss %s kB: %s' % (
    Lmax, p, len(rows), names, not noguard, run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason) if not a.ok else 'not unit, %d basis elements' % len(a.basis))))
if a.ok and not a.is_unit:
    for b in a.basis[:8]: print('   ', str(b)[:200])
