# Last updated 2026-11-24 08:50 by M83 (Claude Fable 5.2)
"""M83 (extension): the global order of tau in the charts of a weight vector at given parameter values: the smallest
k with tau^k in the chart ideal I(t0) of the full rows modulo p (Singular; 0 = none up to kmax). This is (T1) of
Corollary T at t0, at every boundary point of the chart.
usage: orders_at.py SYS.json P w(5) charts(,) kmax t0 [t0 ...]"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart5, pstr5, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]
charts = sys.argv[4].split(','); kmax = int(sys.argv[5])
print('p = %d, weights %s: smallest k with tau^k in I(t0), per chart %s' % (P, w, charts))
for a in sys.argv[6:]:
    num, _, den = a.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, P) % P
    res = []
    for cv in charts:
        yn, rows, lab, Ds = chart5(S, P, w, cv, t0)
        code = ('ring r = %d, (t,%s,tau), dp;\nideal I = %s;\nI = I + ideal(t);\nideal Is = std(I);\nint k; int kk = 0; for (k = 1; k <= %d; k++) { if (kk == 0) { if (reduce(tau^k, Is) == 0) { kk = k; } } }\nprint("K " + string(kk) + " " + string(dim(Is)));\nquit;\n'
                % (P, ','.join(yn), ',\n'.join(pstr5(r, yn) for r in rows), kmax))
        out = singular(code, timeout=300)
        kk = [l for l in out.split('\n') if l.startswith('K ')]
        res.append(kk[0].split()[1] if kk else '?')
    print('  t0 = %s (%d): %s' % (a, t0, ' '.join(res)), flush=True)
