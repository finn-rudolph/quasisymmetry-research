# Last updated 2026-11-21 08:44 by the brief writer of X38 (Claude Opus 5.5)
"""Stage-10 CORE10 (unsplit, all 19 polynomials) on a line (h0, g0, s0) = (a0 + a1 t, b0 + b1 t, c0 + c1 t) mod p,
guard h0 g0 s0 (CORE10's only guards: its 18 pivots are parameter monomials), in a weighted order by the Kummer
substitution x_j -> x_j^(w_j) of the unknowns (K70), written and run through qslib.msolve (-g 2 -l 44 -m 300).
usage: wline10.py P "a0,a1" "b0,b1" "c0,c1" "w_s1v,w_s2v,w_nr2,w_nr3,w_ni2" OUT.ms [threads=2] [timeout=600]"""
import sys, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M46')
import m46lib
from qslib import msolve

P = int(sys.argv[1])
lin = [tuple(Fraction(x) for x in s.split(',')) for s in sys.argv[2:5]]
w = [int(x) for x in sys.argv[5].split(',')]
out = sys.argv[6]
th = int(sys.argv[7]) if len(sys.argv) > 7 else 2
tmo = float(sys.argv[8]) if len(sys.argv) > 8 else 600


def m(c):
    c = Fraction(c)
    return c.numerator % P * pow(c.denominator, -1, P) % P


def pmul(a, b):
    r = {}
    for i, x in a.items():
        for j, y in b.items():
            r[i + j] = (r.get(i + j, 0) + x * y) % P
    return r


lp = [{0: m(c0), 1: m(c1)} for c0, c1 in lin]
powc = {}


def ppow(k, a):
    if (k, a) not in powc:
        r = {0: 1}
        for _ in range(a):
            r = pmul(r, lp[k])
        powc[(k, a)] = r
    return powc[(k, a)]


polys = []
for q in m46lib.load_core('stage10'):
    d = {}
    for e, cp in q.items():
        ew = tuple(x * wj for x, wj in zip(e, w))
        for a, c in cp.items():
            tp = pmul(pmul(ppow(0, a[0]), ppow(1, a[1])), ppow(2, a[2]))
            for k, v in tp.items():
                key = ew + (k,)
                d[key] = (d.get(key, 0) + c * v) % P
    d = {k: v for k, v in d.items() if v}
    if d:
        polys.append(d)
g = pmul(pmul(lp[0], lp[1]), lp[2])
guard = {(0, 0, 0, 0, 0, k): v for k, v in g.items() if v}
names = ['s1v', 's2v', 'nr2', 'nr3', 'ni2', 't']
info = msolve.write_input(out, polys, P, names, guards=[guard])
t0 = time.time()
run = msolve.run_msolve(out, timeout=tmo, mode='g2', threads=th, max_pairs=300, linalg=44)
a = run.answer
print('P %d line %s weights %s: polys %d, sha %s' % (P, sys.argv[2:5], w, info.n_polys, info.sha256[:16]))
if not a.ok:
    print('NO ANSWER (%s), %.1f s, rss %.2f GB' % (a.reason, run.seconds, (run.max_rss_kb or 0) / 1e6))
else:
    print('unit %s, %.1f s, rss %.2f GB' % (a.is_unit, run.seconds, (run.max_rss_kb or 0) / 1e6))
