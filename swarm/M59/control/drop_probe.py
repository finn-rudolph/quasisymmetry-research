# Last updated 2026-11-19 18:20 by M59
"""K64 search: which single equation, dropped from the stage-10 line system, leaves solutions with s != 0 on the line
(a genuine 'exceptional set' for a positive control)?  msolve elimination of t mod P for each dropped row.
usage: drop_probe.py SYS.json P rows(comma or 'all')"""
import sys, os, json, tempfile
from fractions import Fraction
from qslib import msolve

sysf, P = sys.argv[1], int(sys.argv[2])
S = json.load(open(sysf))
names = S['vars']
order = ['T2'] + [n for n in names if n != 'T2'] + ['t']
allp = []
for p in S['polys']:
    d = {}
    for k, e, c in p['terms']:
        ex = [0] * len(order)
        for n, a in zip(names, e):
            ex[order.index(n)] = int(a)
        ex[-1] = int(k)
        q = Fraction(c)
        v = q.numerator % P * pow(q.denominator % P, -1, P) % P
        d[tuple(ex)] = (d.get(tuple(ex), 0) + v) % P
    allp.append({k: v for k, v in d.items() if v})
rows = range(len(allp) - 1) if sys.argv[3] == 'all' else [int(x) for x in sys.argv[3].split(',')]
tmp = os.path.join(os.path.dirname(os.path.abspath(sysf)), 'dropprobe')
os.makedirs(tmp, exist_ok=True)
for j in rows:
    polys = [p for i, p in enumerate(allp) if i != j]
    ms = os.path.join(tmp, 'drop_%d.ms' % j)
    info = msolve.write_input(ms, polys, P, variables=order)
    run = msolve.run_msolve(ms, timeout=60, mode='g2', threads=1, elim=len(info.variables) - 1)
    ans = run.answer
    if not ans.ok:
        print('drop row %2d: NO ANSWER (%s, %.0f s)' % (j, getattr(ans, 'reason', ''), run.seconds), flush=True)
        continue
    el = [g for g in ans.basis if all(v not in g for v in info.variables[:-1])]
    print('drop row %2d: %.1f s, basis %d elements, elimination ideal in t: %s' % (
        j, run.seconds, len(ans.basis), [g[:60] + ('...' if len(g) > 60 else '') for g in el][:2] or '0 (positive-dimensional)'),
        flush=True)
