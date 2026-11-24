# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee: (T1) pointwise by a second engine: at t0 (mod P, given as a/b), Singular std over F_P of
I(t0) + theta^(k+1) + (h theta^k), own transform from the exact rows; theta^k in it?  (D(t0) != 0 is then consistent.)
usage: indep_t1pt.py EXACT.json P CHART theta k t0list [h1;h2]"""
import sys, subprocess, time
from fractions import Fraction
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from indep import *
rows, guard = load(sys.argv[1]); P = int(sys.argv[2]); V, bd, A = parse_chart(sys.argv[3]); th = sys.argv[4]; k = int(sys.argv[5])
t0s = sys.argv[6].split(','); hs = [h for h in (sys.argv[7] if len(sys.argv) > 7 else '').split(';') if h]
it = V.index(th); T = transform(rows, V, bd, A)
for t0s_ in t0s:
    t0 = Fraction(t0s_); tv = modp(t0, P)
    gv = sum(modp(c, P) * pow(tv, kk, P) for kk, c in guard.items()) % P
    gens = []
    for r in T:
        d = {}
        for (kk, u), c in r.items():
            if u[it] >= k + 1: continue
            d[u] = (d.get(u, 0) + modp(c, P) * pow(tv, kk, P)) % P
        s = '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a)) for u, c in d.items() if c)
        if s: gens.append(s)
    gens += ['%s^%d' % (th, k + 1)] + ['(%s)*%s^%d' % (h, th, k) for h in hs]
    code = 'ring r = %d, (%s), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\nprint("THETAK_IN " + string(reduce(%s^%d, G) == 0));\nprint("THETAK1_IN " + string(reduce(%s^%d, G) == 0));\nquit;\n' % (P, ','.join([v for v in V if v not in bd] + bd), ',\n'.join(gens), th, k, th, max(k - 1, 0))
    t1 = time.time(); r = subprocess.run(['Singular', '-q'], input=code, capture_output=True, text=True)
    print('p=%d chart %s theta=%s k=%d h=%s t0=%s (guard %s): %s (%.1f s)' % (P, sys.argv[3].split(';')[0], th, k, hs, t0s_, 'unit' if gv else 'ZERO', ' '.join(l for l in r.stdout.split('\n') if l.startswith('THETA')), time.time() - t1), flush=True)
