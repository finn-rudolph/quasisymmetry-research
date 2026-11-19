"""M42: as wscan10.py, in the coordinates (u, s2, nr2, nr3, ni2) with s1 = u - ni2: weights w in {1..K}^5,
dimension of the zero set of the w-top forms of the 18 stage-10 polys at p0 (mod p) and of its torus part."""
import sys, os, subprocess, itertools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from collections import Counter
K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
p = 32003
P = load_slice(sys.argv[2] if len(sys.argv) > 2 else os.path.join(RUNS, 'core_1_m2_3o2_L10.json'), stage=10)
from math import comb
def subst(q):
    """s1 = u - ni2: (u - ni2)^a = sum_k C(a,k) u^k (-ni2)^(a-k)"""
    out = {}
    for e, c in q.items():
        a = e[0]
        for k in range(a + 1):
            e2 = (k, e[1], e[2], e[3], e[4] + a - k)
            out[e2] = out.get(e2, 0) + c * comb(a, k) * (-1) ** (a - k)
    return {e: c for e, c in out.items() if c != 0}
Q = [subst(q) for q in P]
print('supports in u-coordinates:', [len(q) for q in Q])
systems = {}
for w in itertools.product(range(1, K + 1), repeat=5):
    if math.gcd(*w) != 1:
        continue
    key = tuple(tuple(sorted(face(q, w)[0])) for q in Q)
    systems.setdefault(key, []).append(w)
keys = list(systems)
Xu = ['u', 's2v', 'nr2', 'nr3', 'ni2']
scr = 'LIB "elim.lib";\nring r = %d, (%s), dp;\n' % (p, ','.join(Xu))
for k, key in enumerate(keys):
    tops = [{e: Q[i][e] for e in key[i]} for i in range(len(Q))]
    scr += 'ideal I%d = %s; ideal S%d = std(I%d); def TT%d = sat(I%d, ideal(u*s2v*nr2*nr3*ni2)); ideal T%d; if (typeof(TT%d) == "list") { T%d = TT%d[1]; } else { T%d = TT%d; } print("%d " + string(dim(S%d)) + " " + string(dim(std(T%d))));\n' % (
        k, ','.join(to_str(t, Xu, p) for t in tops), k, k, k, k, k, k, k, k, k, k, k, k, k)
scr += 'quit;\n'
r = subprocess.run(['timeout', '1500', 'Singular', '-q'], input=scr, capture_output=True, text=True)
dims = {}
for line in r.stdout.split('\n'):
    a = line.split()
    if len(a) == 3 and a[0].isdigit():
        dims[int(a[0])] = (int(a[1]), int(a[2]))
print(len(keys), 'distinct systems; (dim, torus dim) histogram:', Counter(dims.values()), r.stderr[-300:])
for k in sorted(range(len(keys)), key=lambda k: dims.get(k, (9, 9)))[:6]:
    print(dims.get(k), 'weights e.g.', systems[keys[k]][:3], 'n', len(systems[keys[k]]))
