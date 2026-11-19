"""M42: scan weights w in {1..K}^5: dimension of the zero set of the w-top forms of the core at a slice (mod p).
Reports the distinct top-form systems with their dimension (2 = curves at infinity, 1 = isolated orbits, 0 = none)."""
import sys, os, subprocess, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
p = 32003
spec = specialise(load_sym(), P0)
systems = {}
for w in itertools.product(range(1, K + 1), repeat=5):
    if __import__('math').gcd(*w) != 1:
        continue
    key = tuple(tuple(sorted(face(q, w)[0])) for q in spec)
    systems.setdefault(key, []).append(w)
print(len(systems), 'distinct top-form systems')
keys = list(systems)
scr = 'ring r = %d, (%s), dp;\n' % (p, ','.join(X))
for k, key in enumerate(keys):
    tops = [{e: spec[i][e] for e in key[i]} for i in range(5)]
    scr += 'ideal I%d = %s; print("%d " + string(dim(std(I%d))));\n' % (k, ','.join(to_str(t, X, p) for t in tops), k, k)
scr += 'quit;\n'
r = subprocess.run(['timeout', '1200', 'Singular', '-q'], input=scr, capture_output=True, text=True)
dims = {}
for line in r.stdout.split('\n'):
    a = line.split()
    if len(a) == 2 and a[0].isdigit():
        dims[int(a[0])] = int(a[1])
from collections import Counter
print('dimension histogram:', Counter(dims.values()))
for k in keys:
    pass
best = sorted(range(len(keys)), key=lambda k: dims.get(k, 9))
for k in best[:12]:
    print('dim', dims.get(k), 'weights e.g.', systems[keys[k]][:4], 'n weights', len(systems[keys[k]]), 'face sizes', [len(x) for x in keys[k]])
