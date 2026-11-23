"""Real root isolation over Q of CORE10's stage-9 fibre (core[0..4]) at a rational parameter point (msolve, char 0).
usage: realiso.py h g s timeout     (h, g, s rationals like 3/5)"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M46')
import m46lib as L
from qslib import msolve
h, g, s = [Fraction(a) for a in sys.argv[1:4]]
tmo = float(sys.argv[4])
core = L.load_core('stage10')[:5]
polys = []
for q in core:
    d = {}
    for e, cp in q.items():
        c = sum(Fraction(cc) * h**a[0] * g**a[1] * s**a[2] for a, cc in cp.items())
        if c:
            d[tuple(e)] = c
    polys.append(d)
path = 'rounds/R10/panel/work_opus/ms/real_%s_%s_%s.ms' % tuple(str(x).replace('/', 'o') for x in (h, g, s))
info = msolve.write_input(path, polys, 0, variables=L.X)
t0 = time.time()
run = msolve.run_msolve(path, timeout=tmo, mode='solve', threads=2)
print('rc', run.returncode, 'time %.1fs' % (time.time() - t0), 'maxrss KB', run.max_rss_kb)
out = open(path + '.out').read() if os.path.exists(path + '.out') else ''
print('output bytes', len(out))
print(out[:300].replace('\n', ' '))
# count real solutions: msolve prints [0, [ [ [a,b], ... ], ... ]] for real roots
import re
print('approx number of real points (count of solution vectors):', out.count('[[') )
