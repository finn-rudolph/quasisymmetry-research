# Last updated 2026-11-23 03:05 by M75 (Claude Fable 5.2)
"""M75 route 1 on X41's chart D != 0: case split for kernel vectors with U1 != 0 (the charts U1 = 0 are decided by
iiscaled.py chart=2, chart=3).
Exact step (macelim.py, linear algebra over Q[r, z, A2]): the fraction-free elimination of the stage <= 11 rows ends in
the row 'U1 = 0' after the removal of polynomial contents; at a kernel point b = (r, z, A2) where none of the removed
non-unit content factors phi_1, ..., phi_m vanishes, every row of the elimination vanishes, so U1 = 0. Hence a kernel
vector with U1 != 0 lies over one of the surfaces phi_k = 0.
Leaves (msolve mod p, CLAIM): for each phi_k the system {scaled rows of stage <= Lrows, U1 = 1, phi_k = 0, chart guard}
in the unknowns U2, U3, A_n, z, r, w. If every leaf is [1], there is no kernel vector with U1 != 0 over the chart.
Pair leaves (also=perm2:seed2 [only2=j1,..]): a kernel vector with U1 != 0 also lies over a content factor psi_j of the
second elimination; for the selected phi_k the leaves are {.., phi_k = 0, psi_j = 0} for ALL j (the base is a curve,
or the surface again if psi_j = phi_k); all [1] for all j clears phi_k.
usage: leaves.py p Lrows perm seed [timeout] [only=k1,k2,..] [also=perm2:seed2] [only2=j1,..]"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import m75lib, macelim
from qslib import msolve
p, Lrows, perm, seed = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
timeout = float(sys.argv[5]) if len(sys.argv) > 5 and '=' not in sys.argv[5] else 60
kv = dict(x.split('=') for x in sys.argv[5:] if '=' in x)
only = [int(x) for x in kv['only'].split(',')] if 'only' in kv else None
threads = int(kv.get('threads', 2))
also = kv.get('also'); only2 = [int(x) for x in kv['only2'].split(',')] if 'only2' in kv else None
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
R = macelim.run(11, perm, seed, verbose=False)
assert R['full'] and R['diag'][-1][0] == '1*U1' and R['diag'][-1][1] == [], R['diag']
phis = sorted(R['contents'].items(), key=lambda kv: (kv[1].total_degree(), len(kv[1]), kv[0]))
print('elimination perm=%s seed=%d: last row is U1 = 0; %d non-unit content factors' % (perm, seed, len(phis)), flush=True)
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
names = ['U1', 'U2', 'U3'] + base + ['z', 'r', 'w']
P0 = []
for sr in srows:
    poly = {}
    for j, c in enumerate(m75lib.UCOLS):
        for mon, co in sr.get(c, {}).items():
            ex = [0] * len(names)
            for i, k in enumerate(mon):
                if k: ex[names.index(S[i])] += k
            ex[j] += 1
            poly[tuple(ex)] = poly.get(tuple(ex), 0) + co
    poly = {k: v for k, v in poly.items() if v != 0}
    if poly: P0.append(poly)
ex = [0] * len(names); ex[0] = 1
P0.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
import sympy as sp
r, z = sp.symbols('r z')
G = sp.Poly(sp.expand(z * r * (r + 8) * (r + 16) * (r - 2) * (r - 8)), r, z)
guard = {tuple([0] * len(names)): Fraction(-1)}
for (er, ez), co in G.terms():
    ex = [0] * len(names); ex[names.index('r')] = er; ex[names.index('z')] = ez; ex[names.index('w')] = 1
    guard[tuple(ex)] = Fraction(int(co))
P0.append(guard)
def topoly(phi):
    q = {}
    for mon, co in phi.to_dict().items():
        ex = [0] * len(names)
        for v, e in zip(['r', 'z', 'A2'], mon):
            if int(e): ex[names.index(v)] = int(e)
        q[tuple(ex)] = Fraction(int(co.p), int(co.q))
    return q
if also:
    R2 = macelim.run(11, also.split(':')[0], int(also.split(':')[1]), verbose=False)
    assert R2['full'] and R2['diag'][-1][0] == '1*U1' and R2['diag'][-1][1] == []
    psis = sorted(R2['contents'].items(), key=lambda kv: (kv[1].total_degree(), len(kv[1]), kv[0]))
    print('second elimination %s: %d content factors' % (also, len(psis)), flush=True)
    for k, (s, phi) in enumerate(phis, 1):
        if only and k not in only: continue
        for j, (s2, psi) in enumerate(psis, 1):
            if only2 and j not in only2: continue
            eqs = [topoly(phi)] + ([] if s2 == s else [topoly(psi)])
            path = '%s/pairleaf_p%d_%d_%d.ms' % (SCR, p, k, j)
            msolve.write_input(path, P0 + eqs, p, names)
            run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads)
            a = run.answer
            out = '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason)[:40] if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))
            print('pair leaf (%d, %d): phi deg %d (%d terms), psi deg %d (%d terms)%s: %.1fs, %s kB: %s' % (k, j, phi.total_degree(), len(phi), psi.total_degree(), len(psi), ' SAME' if s2 == s else '', run.seconds, run.max_rss_kb, out), flush=True)
    sys.exit(0)
res = []
for k, (s, phi) in enumerate(phis, 1):
    if only and k not in only: continue
    q = {}
    for mon, co in phi.to_dict().items():
        ex = [0] * len(names)
        for v, e in zip(['r', 'z', 'A2'], mon):
            if int(e): ex[names.index(v)] = int(e)
        q[tuple(ex)] = Fraction(int(co.p), int(co.q))
    path = '%s/leaf_p%d_L%d_%s_s%d_%d.ms' % (SCR, p, Lrows, perm, seed, k)
    msolve.write_input(path, P0 + [q], p, names)
    run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads)
    a = run.answer
    out = '[1]' if a.ok and a.is_unit else ('NO ANSWER ' + str(a.reason)[:40] if not a.ok else 'NOT unit, %d basis elements, vdim %s' % (len(a.basis), a.vdim()))
    res.append(out)
    vs = [n for n, d in zip(['r', 'z', 'A2'], phi.degrees()) if d]
    print('leaf %2d: phi deg %d, %d terms in %s (%s): %.1fs, %s kB: %s' % (k, phi.total_degree(), len(phi), vs, s[:50], run.seconds, run.max_rss_kb, out), flush=True)
print('summary p=%d rows of stage <= %d, perm=%s seed=%d: %d leaves, %d [1], %d not unit, %d no answer' % (
    p, Lrows, perm, seed, len(res), sum(x == '[1]' for x in res), sum(x.startswith('NOT') for x in res), sum(x.startswith('NO ') for x in res)))
