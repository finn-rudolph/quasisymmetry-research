# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Core poles at the g0-edge, leading order. For a positive weight vector w on the EC9 core (e3_1, e3_2, e3_3, e4_2,
e4_4), take each EC9 equation at g = 0 (and, for comparison, at a random unit g), keep its w-top form in the core
(h, s weight 0). A K-point with g in m, h s units and a core pole gives, after scaling by the largest pole, a nonzero
common zero of these top forms over the residue field. Test: the top forms with (h, s) at a point mod p, saturated
by the irrelevant ideal: [1] = no core pole at that (h, s) for this w.
Usage: corepole_top.py W1,W2,W3,W4,W5 [h s [g]]   (g = 0 default)."""
import pickle, sys, time
from pathlib import Path
from qslib import singular as sg
root = Path(__file__).resolve().parents[2]
P = 65521
with (root / 'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    d = pickle.load(fp)
names = d['names']
cv = d['core_vars']
ci = [names.index(n) for n in cv]
gi, hi, si = names.index('pg'), names.index('ph'), names.index('ps')
w = [int(a) for a in sys.argv[1].split(',')]
hv, sv = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (12345, 34567)
gv = int(sys.argv[4]) if len(sys.argv) > 4 else 0
def red(c):
    return int(c.p) * pow(int(c.q), -1, P) % P if hasattr(c, 'p') else int(c) % P
tops = []
for f in d['core']:
    acc = {}
    for m, c in f.items():
        val = red(c) * pow(hv, m[hi], P) * pow(sv, m[si], P) * pow(gv, m[gi], P) % P
        if not val:
            continue
        key = tuple(m[i] for i in ci)
        acc[key] = (acc.get(key, 0) + val) % P
    acc = {k: v for k, v in acc.items() if v}
    top = max(sum(a * b for a, b in zip(w, k)) for k in acc)
    tops.append({k: v for k, v in acc.items() if sum(a * b for a, b in zip(w, k)) == top})
def ptxt(t):
    return '+'.join(f'{v}*' + '*'.join(f'{x}^{e}' for x, e in zip(['y1','y2','y3','y4','y5'], k) if e) if any(k) else f'{v}' for k, v in t.items())
scr = "LIB \"elim.lib\";\n" + f"""ring r = {P}, (y1,y2,y3,y4,y5), wp({','.join(map(str, w))});
ideal T = {','.join(ptxt(t) for t in tops)};
ideal S = std(T);
{sg.emit("dimT", "dim(S)")}
ideal M = maxideal(1);
ideal Q = sat(S, M);
{sg.emit("dimQ", "dim(std(Q))")}
{sg.emit("unitQ", "size(reduce(1, std(Q))) == 0")}
"""
t0 = time.time()
if '-v' in sys.argv[0:1] or __import__('os').environ.get('SHOWTOP'):
    [print('top', j, ptxt(t)) for j, t in enumerate(tops)]
r = sg.run(scr, timeout=600, max_rss_gb=2.5, cores='0-3')
if not r.ok:
    print('NO ANSWER', r.reason if hasattr(r, 'reason') else '', r.stdout[-500:] if hasattr(r, 'stdout') else '')
    sys.exit(3)
print(f'w={w} (h,s,g)=({hv},{sv},{gv}) top-form terms {[len(t) for t in tops]} dim(top ideal)={r.values["dimT"]} '
      f'projective after saturation: dim={r.values["dimQ"]} unit={r.values["unitQ"]} ({time.time()-t0:.1f} s)')
