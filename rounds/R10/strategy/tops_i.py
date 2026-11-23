# Last updated 2026-11-23 15:52 by the strategy assessor of round 10 (Claude Fable 5.2)
"""First test for the rank-transfer route ((i), CORE10): at a parameter point mod p, do the weighted top forms of
CORE10's rows have a common zero other than 0 (a solution at infinity)?  If not, the weighted Macaulay matrix of
the stage-10 system has full column rank in high degree at that point, and 'rank at a point >= rank at its
reduction' transfers a mod-p computation to characteristic 0 (STRATEGY_i.md, route R-A).
Reads CORE10 through swarm/M46/m46lib.py (read-only: the cache exists).  Writes Singular input to a scratch dir.
usage: tops_i.py P h0 g0 s0 SCRATCH [w1,w2,w3,w4,w5 ...]"""
import sys, os, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'swarm', 'M46'))
import m46lib
from fractions import Fraction

P = int(sys.argv[1])
par = [Fraction(a) for a in sys.argv[2:5]]
scr = sys.argv[5]
WS = [tuple(int(a) for a in w.split(',')) for w in sys.argv[6:]] or [(2, 4, 1, 3, 2), (1, 1, 1, 1, 1), (3, 1, 4, 2, 3)]
parp = [a.numerator % P * pow(a.denominator, -1, P) % P for a in par]
core = m46lib.load_core('stage10')
X = m46lib.X


def spec(q):
    out = {}
    for e, cp in q.items():
        v = 0
        for a, c in cp.items():
            v = (v + c * pow(parp[0], a[0], P) * pow(parp[1], a[1], P) * pow(parp[2], a[2], P)) % P
        if v:
            out[e] = v
    return out


polys = [spec(q) for q in core]


def txt(d):
    return '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(X, e) if a)) for e, v in d.items())


def run(name, ring, body):
    f = os.path.join(scr, name + '.sing')
    open(f, 'w').write(ring + '\n' + body + '\nquit;\n')
    t = time.time()
    r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=900)
    return r.stdout.strip().replace('\n', ' | '), time.time() - t


print('CORE10 at (h0,g0,s0) = %s mod %d; rows: %d; terms per row: %s' % (tuple(str(a) for a in par), P, len(polys),
                                                                        [len(d) for d in polys]))
for w in WS:
    deg = lambda e: sum(a * b for a, b in zip(w, e))
    tops, degs = [], []
    for d in polys:
        D = max(deg(e) for e in d)
        degs.append(D)
        tops.append({e: v for e, v in d.items() if deg(e) == D})
    ring = 'ring r = %d, (%s), wp(%s);' % (P, ','.join(X), ','.join(map(str, w)))
    for label, idx in (('stage 9 rows 0..4', range(5)), ('rows 0..4 + 5,6,8,9', [0, 1, 2, 3, 4, 5, 6, 8, 9]),
                       ('all 19 rows', range(19))):
        body = 'ideal T = %s;\nideal G = std(T);\nprint("dim " + string(dim(G)));\n' % ',\n'.join(txt(tops[i]) for i in idx)
        body += 'if (dim(G) == 0) { print("vdim " + string(vdim(G))); ideal K = kbase(G); int m = 0; int i; ' \
                'for (i = 1; i <= ncols(K); i++) { if (deg(K[i]) > m) { m = deg(K[i]); } } print("maxdeg " + string(m)); }'
        out, el = run('tops_%s_%d' % ('_'.join(map(str, w)), len(list(idx))), ring, body)
        print('weights %s, %s: w-degrees %s; tops: %s  (%.1f s)' % (w, label, [degs[i] for i in idx], out, el))
    # the affine ideal itself, as a control (must be the unit ideal: dim -1)
    body = 'ideal I = %s;\nideal G = std(I);\nprint("dim " + string(dim(G)));\n' % ',\n'.join(txt(d) for d in polys)
    out, el = run('full_%s' % '_'.join(map(str, w)), ring.replace('wp(', 'wp('), body)
    print('weights %s, control, the 19 rows themselves: %s  (%.1f s)' % (w, out, el))
