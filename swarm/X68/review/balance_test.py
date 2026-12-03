"""Brief writer's second test for X68: Kovalevskaya balances at the ends (the content of X62's step).

If the orbit closure is an algebraic CURVE (at fixed constants and W), at each of its places at infinity with
weight w and leading coefficient c (in the torus): X = phi d/dpi, so X(x_i) has valuation w_i + e exactly when
w_i != 0, with leading coefficient lambda w_i c_i, lambda != 0 the same for all i. Hence, at the minimal shift e,
  Yhat_i(c) = lambda c^M w_i c_i  for all i,  lambda != 0,  and  in_w(N_k)(c) = 0.
This is the balance condition. It is NOT automatic (unlike the invariance of in_w(Z), which the first test found
to add nothing). If Yhat vanishes on V(in_w N) the true shift is larger (degenerate direction): not decided here.

(First test docstring follows.)

Setting (fable.md P1; fable's panel check rounds/R14/strategy/fable_check/trop_init.py): X64's phase-quotient
coordinates (t, a, c, d, u, v, j) at X64's random constants (seed 64) mod 65537, delta = 19325; N_k = numerator of
X^k Xi_4. If Z is the Zariski closure of a non-stationary orbit inside V = {N_k = 0}, and w is a weight in Trop(Z),
then the initial variety in_w(Z) (in the torus) is
  (a) contained in V(in_w N_1, ..., in_w N_K)  [fable's test], and
  (b) invariant under the initial derivation in_w(X)  [X(I) in I implies in_w(X)(in_w I) in in_w I], and
  (c) invariant under the one-parameter torus of weight w (automatic for w-homogeneous ideals).
Here we add (b): starting from J = (in_w N_1..N_K) we repeatedly add Xh(g) for g in a standard basis of J, where
Xh = x^M in_w(X) (x^M is a unit on the torus), until stable or the unit ideal. UNIT = direction excluded (at these
constants). We also report whether Xh vanishes identically on the final variety (then (b) says nothing and the next
order decides).

Directions: fable's sample (every 8th of the 1925 surviving directions in {-1,0,1}^7, ordered by size), restricted to
the ones fable did not already exclude.
"""
import itertools
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

X64 = Path(__file__).resolve().parents[2] / 'X64' / 'lane'
sys.path.insert(0, str(X64))
from r4_mod import Model  # noqa: E402

K = int(sys.argv[1]) if len(sys.argv) > 1 else 8
ONLY = sys.argv[4] if len(sys.argv) > 4 else None  # file with directions to run (from a previous output)
NDIR = int(sys.argv[2]) if len(sys.argv) > 2 else 240
TMO = float(sys.argv[3]) if len(sys.argv) > 3 else 20
ROUNDS = 6
HERE = Path(__file__).resolve().parent

model = Model(65537, 64, False, 'quotient')
names = model.names
n = len(names)
num, den = model.num0, model.den0
polys = []
for k in range(1, K + 1):
    num, den = model.prolong(num, den)
    polys.append((np.array(num.monoms(), dtype=np.int64), [int(c) for c in num.coeffs()]))
field = [(np.array(f.monoms(), dtype=np.int64), [int(c) for c in f.coeffs()]) for f in model.field]
M = np.array(model.M, dtype=np.int64)


def initial(E, C, w):
    v = E @ w
    sel = np.nonzero(v == v.min())[0]
    return E[sel], [C[i] for i in sel]


def initial_field(w):
    """Terms of Y_i = x^M X(x_i) with minimal shift <w,alpha> - <w,M> - w_i (common minimum over all i)."""
    shifts = []
    for i, (E, C) in enumerate(field):
        if len(E):
            shifts.append((E @ w - M @ w - w[i]).min())
    e = min(shifts)
    out = []
    for i, (E, C) in enumerate(field):
        if not len(E):
            out.append(([], []))
            continue
        s = E @ w - M @ w - w[i]
        sel = np.nonzero(s == e)[0]
        out.append((E[sel], [C[j] for j in sel]))
    return e, out


def poly_str(E, C, shift=True):
    if len(E) == 0:
        return '0'
    E = np.asarray(E)
    if shift:
        E = E - E.min(axis=0)
    terms = []
    for ex, c in zip(E, C):
        mon = '*'.join('%s^%d' % (s, k) for s, k in zip(names, ex) if k) or '1'
        terms.append('%d*%s' % (c, mon))
    return '+'.join(terms)



def balance_input(forms, Xh, w):
    names_l = list(names) + ['z', 'lam', 'mu']
    lines = ['ring r=65537,(%s),dp;' % ','.join(names_l), 'option(redSB);']
    xm = '*'.join('%s^%d' % (s, k) for s, k in zip(names, M) if k) or '1'
    eqs = [poly_str(E, C) for E, C in forms]
    eqs.append('z*%s-1' % '*'.join(names))
    eqs.append('lam*mu-1')
    for i, (E, C) in enumerate(Xh):
        lhs = poly_str(E, C, shift=False)
        rhs = '%d*lam*%s*%s' % (int(w[i]) % 65537, xm, names[i])
        eqs.append('(%s)-(%s)' % (lhs, rhs))
    lines.append('ideal I=%s;' % ',\n'.join(eqs))
    lines += ['ideal G=std(I);',
              'if (size(G)==1 and deg(G[1])==0) {print("NOBALANCE");} else {print("BALANCE dim "+string(dim(G)));}',
              'quit;']
    return '\n'.join(lines) + '\n'

W = np.array([w for w in itertools.product((-1, 0, 1), repeat=n) if any(w)], dtype=np.int64)
rows = []
for w in W:
    sizes, forms = [], []
    for E, C in polys:
        Ei, Ci = initial(E, C, w)
        sizes.append(len(Ci))
        forms.append((Ei, Ci))
    if min(sizes) >= 2:
        rows.append((sum(sizes), tuple(int(x) for x in w), sizes, forms))
rows.sort(key=lambda r: r[0])
step = max(1, len(rows) // NDIR)
sample = rows[::step][:NDIR]
print('coordinates', names, 'K', K, 'surviving support directions', len(rows), 'sample', len(sample), flush=True)

if ONLY:
    keep = set()
    for line in open(ONLY):
        if 'NONUNIT' in line and line.startswith('('):
            keep.add(tuple(int(x) for x in line.split(')')[0].strip('(').split(',')))
    sample = [r for r in sample if r[1] in keep]
    print('restricted to', len(sample), 'directions from', ONLY, flush=True)
count = {}
for tot, w, sizes, forms in sample:
    e, Xh = initial_field(np.array(w))
    nonzero = [names[i] for i, (E, C) in enumerate(Xh) if len(E)]
    src = balance_input(forms, Xh, np.array(w))
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False, dir=HERE) as f:
        f.write(src)
        path = f.name
    t0 = time.monotonic()
    try:
        out = subprocess.run(['/usr/bin/Singular', '-q', path], capture_output=True, text=True, timeout=TMO,
                             stdin=subprocess.DEVNULL).stdout.strip()
        out = out.replace('\n', ' ') if out else 'EMPTY'
    except subprocess.TimeoutExpired:
        out = 'TIMEOUT'
    Path(path).unlink()
    key = out.split()[0]
    count[key] = count.get(key, 0) + 1
    print(w, 'sizes', sizes[:3], '... e', e, 'Xh moves', nonzero, '->', out, round(time.monotonic() - t0, 2),
          flush=True)
print('result counts', count)
