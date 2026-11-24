# Last updated 2026-11-23 22:35 by M83 (Claude Fable 5.2)
"""M83 (extension): the local structure of a toric chart ideal at a point: translate the listed affine variables,
compute a standard basis in the local degree ordering ds (Singular) and print its elements up to a degree bound,
the multiplicity and the smallest k with theta^k in the local ideal.
usage: local_v.py SYS.json P t0 SPEC "var=value,..." [degbound]"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; spec = sys.argv[4]
shift = dict((a.split('=')[0], int(a.split('=')[1]) % P) for a in sys.argv[5].split(',') if a)
V, bd, A = toric_setup(spec)
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (0, tuple(e[:5])); d[key] = (d.get(key, 0) + int(c) * pow(t0, int(kk), P)) % P
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A)
ps = lambda r: '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(V, k[1:]) if a)) for k, c in r.items())
subs = ''.join('I = subst(I, %s, %s + %d);\n' % (v, v, val) for v, val in shift.items())
code = ('ring r = %d, (%s), ds;\nideal I = %s;\n%sideal Is = std(I);\nprint("local ideal at the point: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n' % (P, ','.join(V), ',\n'.join(ps(r) for r in T), subs) +
        'poly th = %s;\nint k; int kk = 0; for (k = 1; k <= 8; k++) { if (kk == 0) { if (reduce(th^k, Is) == 0) { kk = k; } } }\nprint("smallest k with theta^k in the local ideal: " + string(kk));\n' % '*'.join(bd) +
        'int i; for (i = 1; i <= size(Is); i++) { if (size(Is[i]) <= 6) { print("  " + string(Is[i])); } else { print("  " + string(lead(Is[i])) + " + ... (" + string(size(Is[i])) + " terms; lowest degree " + string(ord(Is[i])) + ")"); } }\nquit;\n')
print('p = %d, t0 = %d, chart %s, point %s (other variables 0)' % (P, t0, spec.split(';')[0], shift))
print(singular(code, timeout=600).strip())
