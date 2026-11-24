# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee: second engine for (T1) of an order-k unit: Singular std over F_p of J = I + theta^(k+1) + (h theta^k) + (zg g(t) - 1),
t a ring variable, from the exact rows (own transform); then reduce(theta^k, std(J)) == 0 means D = 1.
usage: indep_cert.py EXACT.json P CHART theta k [h1;h2] [ordering of ring variables]"""
import sys, subprocess, time
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from indep import *
rows, guard = load(sys.argv[1]); P = int(sys.argv[2]); V, bd, A = parse_chart(sys.argv[3]); th = sys.argv[4]; k = int(sys.argv[5])
hs = [h for h in (sys.argv[6] if len(sys.argv) > 6 else '').split(';') if h]
order = sys.argv[7].split(',') if len(sys.argv) > 7 and sys.argv[7] else [v for v in V if v not in bd] + ['zg'] + bd + ['t']
Dstr = sys.argv[8] if len(sys.argv) > 8 else '1'      # D(t) of the lane's certificate (mod p), default 1
it = V.index(th)
T = transform(rows, V, bd, A)
gens = [sing_poly(r, V, P, drop=lambda u: u[it] >= k + 1) for r in T]
gens = [g for g in gens if g != '0'] + ['%s^%d' % (th, k + 1), 'zg*(%s)-1' % guard_poly(guard, P)] + ['(%s)*%s^%d' % (h, th, k) for h in hs]
code = 'ring r = %d, (%s), dp;\noption(redSB);\nideal J = %s;\nint t0 = timer;\nideal G = std(J);\nprint("SIZE " + string(size(G)));\nprint("THETAK_IN_J " + string(reduce(%s^%d, G) == 0));\nprint("D_THETAK_IN_J " + string(reduce((%s)*%s^%d, G) == 0));\nprint("UNIT " + string(G[1] == 1));\nquit;\n' % (P, ','.join(order), ',\n'.join(gens), th, k, Dstr, th, k)
t0 = time.time()
r = subprocess.run(['Singular', '-q'], input=code, capture_output=True, text=True)
print('indep_cert p=%d chart %s theta=%s k=%d h=%s order %s: %s (%.1f s)' % (P, sys.argv[3].split(';')[0], th, k, hs, ','.join(order), ' '.join(l for l in r.stdout.split('\n') if l[:4] in ('SIZE', 'THET', 'UNIT', 'D_TH')), time.time() - t0))
if r.returncode: print(r.stderr[-500:])
