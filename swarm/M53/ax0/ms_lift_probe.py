# Last updated 2026-11-19 08:33 by M53
"""Probe: Singular std and lift(I, 1) of an msolve input file (support size of a point certificate).
usage: ms_lift_probe.py file.ms [seconds] [std|lift]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from singrun import run
f = sys.argv[1]; sec = float(sys.argv[2]) if len(sys.argv) > 2 else 300; task = sys.argv[3] if len(sys.argv) > 3 else 'lift'
L = open(f).read().split('\n')
vs, p = L[0].strip(), int(L[1])
polys = '\n'.join(L[2:]).strip().rstrip(',')
s = ['ring r = %d, (%s), dp;' % (p, vs), 'option(redSB);', 'ideal I = %s;' % polys,
     'int t0 = timer; system("--ticks-per-sec", 1000); t0 = timer;']
if task == 'std':
    s.append('ideal G = std(I); print("STD size " + string(size(G)) + " first " + string(G[1]) + " ms " + string(timer - t0));')
else:
    s.append('matrix T = lift(I, ideal(1)); print("LIFT ms " + string(timer - t0));')
    s.append('int i; int tot = 0; int nz = 0; int md = 0; for (i = 1; i <= nrows(T); i++) { tot = tot + size(T[i,1]); if (T[i,1] != 0) { nz++; if (deg(T[i,1]) > md) { md = deg(T[i,1]); } } }')
    s.append('print("TOTAL terms " + string(tot) + " nonzero cofactors " + string(nz) + " of " + string(nrows(T)) + " maxdeg " + string(md));')
s.append('quit;')
out = f + '.' + task + '.sing'
open(out, 'w').write('\n'.join(s) + '\n')
rc, el, peak, why = run(out, out + '.out', sec, 2.5)
print(open(out + '.out').read()[-800:])
print('rc', rc, 'elapsed %.1f s peak %.2f GB' % (el, peak), why or '')
