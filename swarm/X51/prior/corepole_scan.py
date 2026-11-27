# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Scan positive weight vectors w in {1..K}^5 on the EC9 core: projective dimension of the common zeros of the w-top
forms of EC9 at (h, s, g) mod 65521 (g = 0: the g0-edge's core poles; g a unit: M40's x-infinity). -1 = empty
(no core pole with those (h, s, g) residues for that w). Usage: corepole_scan.py K h s g"""
import itertools, pickle, sys, time
from collections import Counter
from math import gcd
from pathlib import Path
from qslib import singular as sg
root = Path(__file__).resolve().parents[2]
P = 65521
with (root / 'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    d = pickle.load(fp)
names = d['names']; ci = [names.index(n) for n in d['core_vars']]
gi, hi, si = names.index('pg'), names.index('ph'), names.index('ps')
K, hv, sv, gv = (int(a) for a in sys.argv[1:5])
def red(c):
    return int(c.p) * pow(int(c.q), -1, P) % P if hasattr(c, "p") else int(c) % P
polys = []
for f in d['core']:
    acc = {}
    for m, c in f.items():
        val = red(c) * pow(hv, m[hi], P) * pow(sv, m[si], P) * pow(gv, m[gi], P) % P
        if val:
            key = tuple(m[i] for i in ci)
            acc[key] = (acc.get(key, 0) + val) % P
    polys.append({k: v for k, v in acc.items() if v})
Y = ['y1', 'y2', 'y3', 'y4', 'y5']
def ptxt(t):
    return '+'.join(f'{v}*' + '*'.join(f'{x}^{e}' for x, e in zip(Y, k) if e) if any(k) else f'{v}' for k, v in t.items())
ws = [w for w in itertools.product(range(1, K + 1), repeat=5) if gcd(*w) == 1]
lines = ['LIB "elim.lib";', f'ring r = {P}, (y1,y2,y3,y4,y5), dp;', 'ideal M = maxideal(1); ideal T; ideal Q; int dq;']
for j, w in enumerate(ws):
    tops = []
    for f in polys:
        top = max(sum(a * b for a, b in zip(w, k)) for k in f)
        tops.append({k: v for k, v in f.items() if sum(a * b for a, b in zip(w, k)) == top})
    lines.append(f'T = {",".join(ptxt(t) for t in tops)}; Q = std(sat(std(T), M)); dq = dim(Q) - 1;')
    lines.append(sg.emit(f'w{j}', 'dq'))
t0 = time.time()
r = sg.run('\n'.join(lines), timeout=3000, max_rss_gb=2.5, cores='0-3')
if not r.ok:
    print('NO ANSWER', getattr(r, 'reason', ''))
    sys.exit(3)
res = {ws[j]: int(r.values[f'w{j}']) for j in range(len(ws))}
c = Counter(res.values())
print(f'(h,s,g)=({hv},{sv},{gv}) K={K}: {len(ws)} primitive weights; projective dim -> count {dict(sorted(c.items()))} ({time.time()-t0:.0f} s)')
best = min(res.values())
print('best dim', best, 'e.g.', [w for w, v in res.items() if v == best][:12])
