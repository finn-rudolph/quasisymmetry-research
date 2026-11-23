# Last updated 2026-11-23 15:53 by the strategy assessor of round 10 (Claude Fable 5.2)
"""Scan of weight vectors for CORE10's 19 rows at one parameter point mod p: the dimension of the common zero set
of the weighted top forms (0 = no solution at infinity for that weighting).  One Singular session per chunk.
usage: tops_scan.py P h0 g0 s0 SCRATCH WMAX"""
import sys, os, subprocess, time, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'swarm', 'M46'))
import m46lib
from fractions import Fraction
from math import gcd
from functools import reduce

P = int(sys.argv[1]); par = [Fraction(a) for a in sys.argv[2:5]]; scr = sys.argv[5]; WMAX = int(sys.argv[6])
parp = [a.numerator % P * pow(a.denominator, -1, P) % P for a in par]
core = m46lib.load_core('stage10'); X = m46lib.X
polys = []
for q in core:
    out = {}
    for e, cp in q.items():
        v = 0
        for a, c in cp.items():
            v = (v + c * pow(parp[0], a[0], P) * pow(parp[1], a[1], P) * pow(parp[2], a[2], P)) % P
        if v:
            out[e] = v
    polys.append(out)
txt = lambda d: '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(X, e) if a)) for e, v in d.items())
ws = [w for w in itertools.product(range(1, WMAX + 1), repeat=5) if reduce(gcd, w) == 1]
res = {}
t0 = time.time()
CH = 200
for k in range(0, len(ws), CH):
    body = []
    for w in ws[k:k + CH]:
        deg = lambda e: sum(a * b for a, b in zip(w, e))
        tops = []
        for d in polys:
            D = max(deg(e) for e in d)
            tops.append({e: v for e, v in d.items() if deg(e) == D})
        body.append('ring r = %d, (%s), dp;\nideal T = %s;\nideal G = std(T);\nprint("W %s " + string(dim(G)));\nkill r;'
                    % (P, ','.join(X), ',\n'.join(txt(t) for t in tops), ','.join(map(str, w))))
    f = os.path.join(scr, 'scan_%d.sing' % k)
    open(f, 'w').write('\n'.join(body) + '\nquit;\n')
    r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=3000)
    for line in r.stdout.split('\n'):
        if line.startswith('W '):
            _, w, d = line.split()
            res[w] = int(d)
hist = {}
for w, d in res.items():
    hist[d] = hist.get(d, 0) + 1
print('CORE10 (19 rows) at %s mod %d: %d primitive weight vectors in {1..%d}^5, %d answered, %.0f s'
      % (tuple(str(a) for a in par), P, len(ws), WMAX, len(res), time.time() - t0))
print('dimension of the zero set of the top forms -> number of weight vectors:', dict(sorted(hist.items())))
best = min(hist) if hist else None
print('weights with the smallest dimension %s:' % best, [w for w, d in res.items() if d == best][:40])
