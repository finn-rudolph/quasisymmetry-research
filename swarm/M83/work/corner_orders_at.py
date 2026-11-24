# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
"""M83 (extension): (T1) pointwise with theta = T in a two-variable toric chart: the smallest a such that T^a lies
in the chart ideal I(t0) locally at EVERY point with T = 0, i.e. (I : T^a) + (T) = (1), and the same at every CORNER
point, (I : T^b) + (T, U) = (1) (Singular, modulo p; 0 = none up to amax). Also the length of the corner scheme I + (T, U).
usage: corner_orders_at.py SYS.json P NAME SPEC amax t0 [t0 ...]"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); name = sys.argv[3]; spec = sys.argv[4]; amax = int(sys.argv[5])
V, bd, A = toric_setup(spec)
raw = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    raw.append([(int(kk), tuple(e[:5]), int(c) % P) for kk, e, c in p_['terms']])
res = []
for a in sys.argv[6:]:
    num, _, den = a.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, P) % P
    rows = []
    for terms in raw:
        d = {}
        for kk, e, c in terms:
            d[(0, e)] = (d.get((0, e), 0) + c * pow(t0, kk, P)) % P
        rows.append({x: v for x, v in d.items() if v})
    T = toric_transform(rows, V, bd, A)
    ps = lambda r: '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, x) for n, x in zip(V, key[1:]) if x)) for key, c in r.items())
    code = ('ring r = %d, (%s), dp;\nideal I = %s;\nideal Is = std(I);\nint a; int aa = 0; ideal Q;\nfor (a = 1; a <= %d; a++) { if (aa == 0) { Q = std(quotient(Is, ideal(%s^a)) + ideal(%s)); if (reduce(1, Q) == 0) { aa = a; } } }\n'
            'int b; int bb = 0; for (b = 1; b <= %d; b++) { if (bb == 0) { Q = std(quotient(Is, ideal(%s^b)) + ideal(%s)); if (reduce(1, Q) == 0) { bb = b; } } }\n'
            'ideal C = std(Is + ideal(%s));\nprint("A " + string(aa) + " " + string(bb) + " " + string(dim(C)) + " " + string(vdim(C)));\nquit;\n' % (P, ','.join(V), ',\n'.join(ps(r) for r in T), amax, bd[0], bd[0], amax, bd[0], ','.join(bd), ','.join(bd)))
    out = singular(code, timeout=600)
    k = [l for l in out.split('\n') if l.startswith('A ')]
    res.append('%s:%s/%s(%s pts)' % ((a,) + tuple(k[0].split()[i] for i in (1, 2, 4)) if k else (a, '?', '?', '?')))
    if k: cz = k[0].split()[2:]
print('chart %s: smallest a with T^a in I(t0) at every point of T = 0 / at every corner point T = U = 0 (length of the corner scheme), per t0: %s' % (name, ' '.join(res)), flush=True)
