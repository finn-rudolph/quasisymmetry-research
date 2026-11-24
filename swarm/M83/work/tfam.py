# Last updated 2026-11-23 22:05 by M83 (Claude Fable 5.2)
"""M83 (extension): J_k = I + theta^k of a toric chart (chartlib.toric_setup; theta = product of the boundary
variables) as a family over the line: t an unknown, guard polynomial inverted (zg), block order (chart variables,
boundary variables last) >> t, msolve -g 2 -e, modulo p. Prints the minimal leading monomials (sha256) and the roots
of the leading coefficients of all basis elements; saves the minimal elements for trecon.py.
usage: tfam.py SYS.json P NAME SPEC k SCRATCH [threads] [timeout]"""
import sys, json, os, hashlib, pickle
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform
from qslib import msolve
from flint import nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); name = sys.argv[3]; spec = sys.argv[4]; k = int(sys.argv[5]); scr = sys.argv[6]
threads = int(sys.argv[7]) if len(sys.argv) > 7 else 2; timeout = float(sys.argv[8]) if len(sys.argv) > 8 else 600
tag = os.path.basename(sys.argv[1]).split('_N10')[0]
V, bd, A = toric_setup(spec)
rows = []; G = {}
for p_ in S['polys']:
    if p_['label'] == 'inv':
        for kk, e, c in p_['terms']:
            if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
        continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % P
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A, k)
aff = [v for v in V if v not in bd]
order = aff + ['zg'] + bd + ['t']; nv = len(order)
pos = {v: i for i, v in enumerate(order)}
polys = []
for r in T:
    d = {}
    for key, c in r.items():
        e = [0] * nv; e[pos['t']] = key[0]
        for j, v in enumerate(V): e[pos[v]] = key[1 + j]
        d[tuple(e)] = c
    if d: polys.append(d)
th = [0] * nv
for b in bd: th[pos[b]] = k
polys.append({tuple(th): 1})
gd = {}
for kk, c in G.items():
    if c:
        e = [0] * nv; e[pos['zg']] = 1; e[pos['t']] = kk; gd[tuple(e)] = c
gd[(0,) * nv] = P - 1; polys.append(gd)
path = os.path.join(scr, 'tfam_%s_%d_%s_k%d.ms' % (tag, P, name, k))
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, elim=nv - 1)
a = run.answer
if not a.ok:
    print('p = %d, line %s, toric chart %s, k = %d: msolve NO ANSWER (%s) after %.0f s: unfinished' % (P, tag, name, k, a.reason, run.seconds)); sys.exit(0)
def dpkey(ee): return (sum(ee), tuple(-x for x in reversed(ee)))
best, roots, nonlin = {}, set(), set()
for g in a.basis:
    d = {e: int(c) % P for e, c in msolve.parse_polynomial(g, order).items()}
    top = max(set(e[:nv - 1] for e in d), key=dpkey)
    co = {e[nv - 1]: c for e, c in d.items() if e[:nv - 1] == top}
    dl = max(co)
    if sum(top) == 0:
        print('   element in t alone:', g[:120]); continue
    if dl > 0:
        for f, mlt in nmod_poly([co.get(i, 0) for i in range(dl + 1)], P).factor()[1]:
            cf = [int(x) for x in f.coeffs()]
            if len(cf) == 2: roots.add((-cf[0] * pow(cf[1], -1, P)) % P)
            else: nonlin.add(tuple(cf))
    if top not in best or dl < best[top][0]: best[top] = (dl, d)
mins = [m for m in best if not any(m2 != m and all(x <= y for x, y in zip(m2, m)) for m2 in best)]
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(order, m) if e) for m in mins)
def small(v):
    for b in range(1, 300):
        a_ = v * b % P
        if a_ > P // 2: a_ -= P
        if abs(a_) <= 300: return '%d/%d' % (a_, b) if b > 1 else str(a_)
    return str(v)
print('p = %d, line %s, toric chart %s, k = %d: %d basis elements, %.1f s; minimal leading monomials %d, sha256 %s; roots of the leading coefficients: %s%s' %
      (P, tag, name, k, len(a.basis), run.seconds, len(mins), hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16], sorted(small(v) for v in roots),
       ('; non-linear factors of degrees %s' % sorted(len(f) - 1 for f in nonlin)) if nonlin else ''), flush=True)
pickle.dump({'order': order, 'mins': {m: best[m] for m in mins}, 'P': P, 'spec': spec, 'k': k, 'roots': sorted(roots), 'nonlin': sorted(nonlin)},
            open(os.path.join(scr, 'tfam_%s_%d_%s_k%d.pkl' % (tag, P, name, k)), 'wb'))
