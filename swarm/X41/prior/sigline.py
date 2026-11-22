"""X41 prior-art test (I3): the projection of Sigma (sigma.py) to a line of the (h0, g0)-plane, mod p.

On the line (h0, g0) = (h0, t) (or (t, g0)) with t symbolic: unknowns a_n, v (v_s0 = 1, mode s0), t; msolve -e
eliminates a and v; the answer is the ideal of the t-values over which J has a kernel vector leaving s0 = 0.
usage: sigline.py L h0|t g0|t p [timeout]
"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
from qslib import msolve
from jrank import load

L, H, G, p = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
TO = float(sys.argv[5]) if len(sys.argv) > 5 else 900
par, cols, rows = load(L)
avars = par[2:]
used = set(i for st, lab, r in rows for v in cols if v in r for e, c in r[v] for i, k in enumerate(e[2:]) if k)
av = [avars[i] for i in sorted(used)]
names = av + ['v_' + c for c in cols] + ['t']
na, nv = len(av), len(cols)
polys = []
for st, lab, r in rows:
    d = {}
    for j, v in enumerate(cols):
        for e, c in r.get(v, []):
            ex = [0] * len(names)
            cc = c
            if H == 't':
                ex[-1] += e[0]
            else:
                cc = cc * Fraction(H) ** e[0]
            if G == 't':
                ex[-1] += e[1]
            else:
                cc = cc * Fraction(G) ** e[1]
            for i, k in enumerate(e[2:]):
                if k:
                    ex[av.index(avars[i])] = k
            ex[na + j] = 1
            ex = tuple(ex)
            d[ex] = d.get(ex, 0) + cc
    d = {k: x for k, x in d.items() if x != 0}
    if d:
        polys.append(d)
ex = [0] * len(names); ex[na + cols.index('s0')] = 1
polys.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
tag = 'sigline_L%d_%s_%s_p%d' % (L, H.replace('/', 'o').replace('-', 'm'), G.replace('/', 'o').replace('-', 'm'), p)
path = os.path.join(HERE, 'runs', tag + '.ms')
info = msolve.write_input(path, polys, p, names)
run = msolve.run_msolve(path, timeout=TO, mode='g2', threads=4, elim=na + nv)
ans = run.answer
if not ans.ok:
    res = 'NO ANSWER (%s)' % ans.reason
elif ans.is_unit:
    res = '[1]'
else:
    el = ans.elimination_ideal()
    res = 'elimination ideal: %d elements; %s' % (len(el), [g[:300] for g in el[:3]])
print('%s: %d eqs, sha256 %s, %.1fs, maxrss %s kB: %s' % (tag, len(polys), info.sha256[:12], run.seconds,
                                                         run.max_rss_kb, res), flush=True)
