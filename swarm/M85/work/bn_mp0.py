# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: where is the unit Bn needed? A boundary point of B_n with mp != 0 lies in B_s (overlap). The boundary points
with mp = 0: the ideal J_1(Bn) + (mp) modulo p with t a variable; its elimination ideal in F_p[t] (msolve -e).
A non-zero generator e(t) means: no sheet of the boundary family lies in mp = 0, and Bn is needed only over the
roots of e. usage: bn_mp0.py SYS.json P SPEC SCRATCH [extra variable = mp]"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform
from qslib import msolve
from flint import nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); spec = sys.argv[3]; scr = sys.argv[4]; xv = sys.argv[5] if len(sys.argv) > 5 else 'mp'
V, bd, A = toric_setup(spec); aff = [v for v in V if v not in bd]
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
T = toric_transform(rows, V, bd, A, 1, bd)
order = aff + ['zg', 't']; nv = len(order); polys = []
for r in T:
    d = {}
    for key, c in r.items():
        if key[1 + V.index(bd[0])]: continue
        e = [0] * nv; e[-1] = key[0]
        for j, v in enumerate(aff): e[j] = key[1 + V.index(v)]
        d[tuple(e)] = (d.get(tuple(e), 0) + c) % P
    d = {a: v for a, v in d.items() if v}
    if d: polys.append(d)
e = [0] * nv; e[aff.index(xv)] = 1; polys.append({tuple(e): 1})
gd = {}
for kk, c in G.items():
    if c:
        e = [0] * nv; e[nv - 2] = 1; e[-1] = kk; gd[tuple(e)] = c
gd[(0,) * nv] = P - 1; polys.append(gd)
path = os.path.join(scr, 'bn_mp0_%d.ms' % P)
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=600, mode='g2', threads=3, elim=nv - 1)
a = run.answer
if not a.ok:
    print('p = %d: msolve NO ANSWER (%s): unfinished' % (P, a.reason)); sys.exit(0)
if a.is_unit:
    print('p = %d: J_1 + (%s) (+ guard inverse) is the UNIT ideal over the whole line: no boundary point with %s = 0 at any t0' % (P, xv, xv)); sys.exit(0)
el = [g for g in a.basis if not any(v in g for v in aff + ['zg'])]
print('p = %d, chart %s, boundary %s = 0, extra equation %s = 0: block-order basis %d elements, %.1f s; elements in t alone: %d' % (P, spec.split(';')[0], bd[0], xv, len(a.basis), run.seconds, len(el)))
def small(v):
    for b in range(1, 300):
        a_ = v * b % P
        if a_ > P // 2: a_ -= P
        if abs(a_) <= 300: return '%d/%d' % (a_, b) if b > 1 else str(a_)
    return str(v)
for g in el:
    d = msolve.parse_polynomial(g, order); co = {e_[-1]: int(c) % P for e_, c in d.items()}
    f = nmod_poly([co.get(i, 0) for i in range(max(co) + 1)], P)
    fac = ['root %s (%d)%s' % (small((-int(h.coeffs()[0]) * pow(int(h.coeffs()[1]), -1, P)) % P), (-int(h.coeffs()[0]) * pow(int(h.coeffs()[1]), -1, P)) % P, '^%d' % m if m > 1 else '') if h.degree() == 1 else 'degree %d%s' % (h.degree(), '^%d' % m if m > 1 else '') for h, m in f.factor()[1]]
    print('   e(t) of degree %d: %s' % (f.degree(), '; '.join(fac)))
os.remove(path)
