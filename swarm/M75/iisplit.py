# Last updated 2026-11-23 02:22 by M75 (Claude Fable 5.2)
"""M75 route 1 on X41's chart, with the top background split off. In the scaled homogeneous system M(r, z, A) U = 0
(m75lib; rows of stage <= Lmax, s0 column dropped) the top background A_top (A6 at Lmax = 10, A7 at 11) occurs in the
U-columns only as  c(r) * A_top * ell(U),  ell(U) = -(r+4) U1 + 2 (r - z + 48) U2, c a chart unit (checked here by
exact division for every row that contains A_top). Hence the kernel locus is the union of
  case a: ell(U) != 0: the rows without A_top, with the normalisation ell(U) = 1 (the rows with A_top then determine
          A_top and impose nothing);
  case b: ell(U) = 0: all rows with A_top set to 0, and a normalisation of U (chart=j: U_i = 0 for i < j, U_j = 1).
Unknowns: U, the lower A's, z, r, and w with w z delta(r) = 1. msolve mod p; [1] in case a and in every chart of case b
means: no kernel vector with v_s0 = 0 at any background over any (h0, g0) of the chart D != 0 (mod p, CLAIM).
usage: iisplit.py Lmax p case [timeout] [chart=j] [r=..] [z=..] [drop=k]   (drop=k: also split off the next k-1 tops? no: unused)"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import m75lib
from qslib import msolve
Lmax, p, case = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
timeout = float(sys.argv[4]) if len(sys.argv) > 4 and '=' not in sys.argv[4] else 600
kv = dict(x.split('=') for x in sys.argv[4:] if '=' in x)
chart = int(kv.pop('chart', 0)); threads = int(kv.pop('threads', 2))
fix = {k: Fraction(v) for k, v in kv.items()}
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
S = m75lib.SNAMES
ctx, rows = m75lib.scaled_matrix(Lmax)
g = dict(zip(S, ctx.gens()))
top = max((n for n in S[2:] if any(e.degrees()[S.index(n)] for st, lab, ents in rows for e in ents)), key=S.index)
k = S.index(top)
ell = [-(g['r'] + 4), 2 * (g['r'] - g['z'] + 48), 0 * g['r']]
with_top, without = [], []
for st, lab, ents in rows:
    if not any(e.degrees()[k] for e in ents): without.append(ents); continue
    assert all(e.degrees()[k] <= 1 for e in ents)
    co = [ctx.from_dict({m[:k] + (0,) + m[k+1:]: c for m, c in e.to_dict().items() if m[k] == 1}) for e in ents]
    rest = [ctx.from_dict({m: c for m, c in e.to_dict().items() if m[k] == 0}) for e in ents]
    assert co[2].is_zero()
    c = co[0] / ell[0]                                  # exact division (raises if not divisible)
    assert c * ell[0] == co[0] and c * ell[1] == co[1]
    cf, fac = c.factor()
    assert all(str(f) in ('r', 'r + 8', 'r + 16', 'r - 2', 'r - 8', 'z') for f, m in fac), fac
    with_top.append((lab, rest, str(cf), [(str(f), m) for f, m in fac]))
print('Lmax=%d: top background %s occurs in %d of %d distinct rows, each time as c(r)*%s*ell(U): %s' % (
    Lmax, top, len(with_top), len(rows), top, [(x[0], x[2], x[3]) for x in with_top]), flush=True)
if case == 'a':
    M = without; extra = [ell + [-1]]                   # ell(U) - 1
else:
    M = without + [x[1] for x in with_top]; extra = [ell + [0]]
used = set()
for ents in M:
    for e in ents: used |= {S[i] for i, d in enumerate(e.degrees()) if d}
base = [n for n in ['A7', 'A6', 'A5', 'A4', 'A3', 'A2'] if n in used]
names = ['U1', 'U2', 'U3'] + base + [n for n in ['z', 'r'] if n not in fix] + ['w']
def mk(e, ucol=None, into=None):
    out = {} if into is None else into
    for mon, co in e.to_dict().items():
        ex = [0] * len(names); c = Fraction(int(co.p), int(co.q))
        for i, d in enumerate(mon):
            d = int(d)
            if not d: continue
            if S[i] in fix: c *= fix[S[i]] ** d
            else: ex[names.index(S[i])] += d
        if ucol is not None: ex[ucol] += 1
        out[tuple(ex)] = out.get(tuple(ex), 0) + c
    return out
P = []
for ents in M:
    q = {}
    for j, e in enumerate(ents): mk(e, j, q)
    q = {a: b for a, b in q.items() if b != 0}
    if q: P.append(q)
for ents in extra:
    q = {}
    for j, e in enumerate(ents[:3]): mk(e, j, q)
    if ents[3]: q[tuple([0] * len(names))] = Fraction(ents[3])
    P.append({a: b for a, b in q.items() if b != 0})
if case == 'b':
    assert chart in (1, 2, 3)
    for j in range(chart - 1):
        ex = [0] * len(names); ex[j] = 1; P.append({tuple(ex): Fraction(1)})
    ex = [0] * len(names); ex[chart - 1] = 1; P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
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
path = '%s/iisplit_L%d_p%d_%s%d_%s.ms' % (SCR, Lmax, p, case, chart, '_'.join('%s%s' % (a, str(b).replace('/', 'o')) for a, b in fix.items()))
msolve.write_input(path, P, p, names)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads)
a = run.answer
print('iisplit Lmax=%d p=%d case %s chart=%d fix=%s: %d equations, unknowns %s: %.1fs, maxrss %s kB: %s' % (
    Lmax, p, case, chart, {a_: str(b) for a_, b in fix.items()}, len(P), names, run.seconds, run.max_rss_kb,
    '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason) if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))), flush=True)
if a.ok and not a.is_unit:
    for b in a.basis[:6]: print('   ', str(b)[:300])
