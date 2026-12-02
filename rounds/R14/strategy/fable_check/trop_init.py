"""Second small check (fable, strategy panel): leading-order systems at infinity.

For directions w that survive the support test of trop_scan.py, take the initial forms in_w(N_k), k = 1..K, of X64's
prolonged level-4 numerators (phase-quotient coordinates, X64's constants mod 65537) and ask Singular whether they
generate the unit ideal on the torus (z*t*a*c*d*u*v*j = 1). UNIT means: no subvariety of {N_k = 0, k <= K} in the
torus approaches the toric boundary in direction w. Read-only use of swarm/X64/lane/r4_mod.py.
"""
import itertools
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

sys.path.insert(0, sys.argv[1])
from r4_mod import Model  # noqa: E402

K = int(sys.argv[2])
NDIR = int(sys.argv[3])
TMO = float(sys.argv[4])
model = Model(65537, 64, False, 'quotient')
names = model.names
n = len(names)
num, den = model.num0, model.den0
polys = []
for k in range(1, K + 1):
    num, den = model.prolong(num, den)
    E = np.array(num.monoms(), dtype=np.int32)
    C = np.array([int(c) for c in num.coeffs()], dtype=np.int64)
    polys.append((E, C))

W = np.array([w for w in itertools.product((-1, 0, 1), repeat=n) if any(w)], dtype=np.int32)
rows = []
for w in W:
    sizes, forms = [], []
    for E, C in polys:
        v = E @ w
        sel = v == v.min()
        sizes.append(int(sel.sum()))
        forms.append((E[sel], C[sel]))
    if min(sizes) >= 2:
        rows.append((sum(sizes), tuple(int(x) for x in w), sizes, forms))
rows.sort(key=lambda r: r[0])
print('surviving directions', len(rows), flush=True)
step = max(1, len(rows) // NDIR)
sample = rows[::step][:NDIR]


def singular_input(forms):
    gens = []
    for E, C in forms:
        E = E - E.min(axis=0)
        terms = []
        for e, c in zip(E, C):
            mon = '*'.join('%s^%d' % (s, k) for s, k in zip(names, e) if k) or '1'
            terms.append('%d*%s' % (c, mon))
        gens.append('+'.join(terms))
    return ('ring r=65537,(%s,z),dp;\nideal I=%s,z*%s-1;\nideal G=slimgb(I);\n'
            'if (size(G)==1 and deg(G[1])==0) {print("UNIT");} else {print("NONUNIT dim "+string(dim(std(G))));}\n'
            'quit;\n') % (','.join(names), ',\n'.join(gens), '*'.join(names))


def run(row):
    tot, w, sizes, forms = row
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as f:
        f.write(singular_input(forms))
        path = f.name
    t0 = time.monotonic()
    try:
        out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=TMO, stdin=subprocess.DEVNULL).stdout.strip()
        out = out.splitlines()[-1] if out else 'EMPTY-OUTPUT'
    except subprocess.TimeoutExpired:
        out = 'TIMEOUT'
    return w, sizes, out, round(time.monotonic() - t0, 2)


count = {}
with ThreadPoolExecutor(4) as ex:
    for w, sizes, out, sec in ex.map(run, sample):
        key = out.split()[0]
        count[key] = count.get(key, 0) + 1
        if key != 'UNIT':
            print(w, sizes, out, sec, flush=True)
print('tested', len(sample), 'result counts', count)
