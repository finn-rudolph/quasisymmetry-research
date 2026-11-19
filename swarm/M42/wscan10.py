"""M42: scan weights w in {1..K}^5: dim of the zero set of the w-top forms of the 18 stage-10 polys at p0 (mod p),
and dim of its torus part (saturation by the product of the variables)."""
import sys, os, subprocess, itertools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
p = 32003
P = load_slice(os.path.join(RUNS, 'core_1_m2_3o2_L10.json'), stage=10)
systems = {}
for w in itertools.product(range(1, K + 1), repeat=5):
    if math.gcd(*w) != 1:
        continue
    key = tuple(tuple(sorted(face(q, w)[0])) for q in P)
    systems.setdefault(key, []).append(w)
print(len(systems), 'distinct top-form systems', flush=True)
keys = list(systems)
scr = 'LIB "elim.lib";\nring r = %d, (%s), dp;\n' % (p, ','.join(X))
for k, key in enumerate(keys):
    tops = [{e: P[i][e] for e in key[i]} for i in range(len(P))]
    scr += 'ideal I%d = %s; ideal S%d = std(I%d); def TT%d = sat(I%d, ideal(s1v*s2v*nr2*nr3*ni2)); ideal T%d; if (typeof(TT%d) == "list") { T%d = TT%d[1]; } else { T%d = TT%d; } print("%d " + string(dim(S%d)) + " " + string(dim(std(T%d))));\n' % (
        k, ','.join(to_str(t, X, p) for t in tops), k, k, k, k, k, k, k, k, k, k, k, k, k)
scr += 'quit;\n'
r = subprocess.run(['timeout', '1500', 'Singular', '-q'], input=scr, capture_output=True, text=True)
dims = {}
for line in r.stdout.split('\n'):
    a = line.split()
    if len(a) == 3 and a[0].isdigit():
        dims[int(a[0])] = (int(a[1]), int(a[2]))
from collections import Counter
print('(dim, torus dim) histogram:', Counter(dims.values()), r.stderr[-500:])
for k in sorted(range(len(keys)), key=lambda k: dims.get(k, (9, 9)))[:10]:
    print(dims.get(k), 'weights e.g.', systems[keys[k]][:3], 'n', len(systems[keys[k]]))
