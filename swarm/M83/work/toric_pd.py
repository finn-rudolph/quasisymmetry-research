# Last updated 2026-11-23 22:50 by M83 (Claude Fable 5.2)
"""M83 (extension): primary decomposition (Singular primdecGTZ) of a toric chart ideal at one parameter value t0,
rows modulo p truncated modulo theta^k (the chart ideal equals J_k when theta^k lies in it).
usage: toric_pd.py SYS.json P t0 SPEC k"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; spec = sys.argv[4]; k = int(sys.argv[5])
V, bd, A = toric_setup(spec)
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (0, tuple(e[:5])); d[key] = (d.get(key, 0) + int(c) * pow(t0, int(kk), P)) % P
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A, k)
ps = lambda r: '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(V, kk[1:]) if a)) for kk, c in r.items())
aff = [v for v in V if v not in bd]
code = ('LIB "primdec.lib";\nring r = %d, (%s,%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal((%s)^%d);\nideal Is = std(I);\nprint("J_%d: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n' % (P, ','.join(aff), ','.join(bd), ',\n'.join(ps(r) for r in T), '*'.join(bd), k, k) +
        'list L = primdecGTZ(Is);\nint i; int j; ideal Q;\nfor (i = 1; i <= size(L); i++) {\n  Q = std(L[i][1]);\n  print("-- primary " + string(i) + ": dim " + string(dim(Q)) + " mult " + string(mult(Q)) + "; prime: " + string(std(L[i][2])));\n'
        '  for (j = 1; j <= size(Q); j++) { if (size(Q[j]) <= 8) { print("     " + string(Q[j])); } else { print("     " + string(lead(Q[j])) + " + ... (" + string(size(Q[j])) + " terms)"); } }\n}\nquit;\n')
print('p = %d, t0 = %d, chart %s, J_%d' % (P, t0, spec.split(';')[0], k))
print(singular(code, timeout=900).strip())
