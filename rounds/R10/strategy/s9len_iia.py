# Last updated 2026-11-23 16:21 by the strategy assessor of round 10 (Claude Fable 5.2)
"""Census of the length of the non-symmetric stage-9 fibre of (ii-a) (M52's chart N in ratio form with the inverse
row zt * nr2 * guards - 1; generic value 338) at every point t of F_p on a line (h0, g0) = (a + b t, c + d t).
A length below 338 at a point where the guards are non-zero is a sheet that escaped (to infinity or into nr2 = 0):
the locus where the integrality lemma does not apply (STRATEGY_i.md, Sec. 7 (a)).
Input: the line system written by swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 9 --p P --line a,b,c,d --json.
usage: s9len_iia.py SYS.json P a,b,c,d SCRATCH"""
import sys, os, json, subprocess, time
from fractions import Fraction

S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); LINE = [int(x) for x in sys.argv[3].split(',')]; scr = sys.argv[4]
names = S['vars']
body = []
skipped = []
for t0 in range(P):
    h0 = (LINE[0] + LINE[1] * t0) % P; g0 = (LINE[2] + LINE[3] * t0) % P
    if h0 == 0 or g0 == 0 or (8 * h0 + g0) % P == 0:
        skipped.append(t0)
        continue
    polys = []
    for p in S['polys']:
        d = {}
        for k, e, c in p['terms']:
            c = Fraction(c)
            v = c.numerator % P * pow(c.denominator, -1, P) * pow(t0, int(k), P) % P
            d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
        terms = ['%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)) for e, v in d.items() if v]
        if terms:
            polys.append('+'.join(terms))
    body.append('ring r = %d, (%s), dp;\nideal I = %s;\nideal G = std(I);\nprint("T %d " + string(dim(G)) + " " + string(vdim(G)));\nkill r;'
                % (P, ','.join(names), ',\n'.join(polys), t0))
f = os.path.join(scr, 's9len_%d_%s.sing' % (P, '_'.join(map(str, LINE))))
open(f, 'w').write('\n'.join(body) + '\nquit;\n')
t = time.time()
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=3000)
hist = {}
low = []
for line in r.stdout.split('\n'):
    if line.startswith('T '):
        _, t0, dm, vd = line.split()
        hist[(int(dm), int(vd))] = hist.get((int(dm), int(vd)), 0) + 1
        if (int(dm), int(vd)) != (0, 338):
            low.append((int(t0), int(dm), int(vd)))
print('p = %d, line (h0, g0) = (%d + %d t, %d + %d t): %d points, %d on guards skipped; (dim, vdim) -> count: %s; '
      'points with another value: %s  (%.0f s)' % (P, LINE[0], LINE[1], LINE[2], LINE[3], P - len(skipped), len(skipped),
                                                 dict(sorted(hist.items())), low, time.time() - t))
