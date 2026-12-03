"""Positive control for balance_test.py: balances of the quotient flow X alone (no Xi_4 conditions), for weight
vectors in a larger box, filtered by the necessary support condition (every coordinate with w_i != 0 must have terms
at the common minimal shift). Prints the directions that admit a balance (lambda != 0, c in the torus)."""
import itertools, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
sys.argv = [sys.argv[0], '1', '1', '8'] + sys.argv[1:]
BOX = int(sys.argv[4]) if len(sys.argv) > 4 else 2
src_text = open(Path(__file__).with_name('balance_test.py')).read()
pre = src_text[:src_text.index("W = np.array(")]
exec(compile(pre, 'balance_test_pre', 'exec'))
rng_dirs = [w for w in itertools.product(range(-BOX, BOX + 1), repeat=n) if any(w)]
W = np.array(rng_dirs, dtype=np.int64)
g = np.gcd.reduce(np.abs(W), axis=1); W = W[g == 1]
keep = []
for w in W:
    shifts = []
    for i, (E, C) in enumerate(field):
        shifts.append((E @ w - M @ w - w[i]).min() if len(E) else 10**9)
    e = min(shifts)
    ok = all((shifts[i] == e) for i in range(n) if w[i] != 0)
    if ok:
        keep.append(w)
print('box', BOX, 'primitive directions', len(W), 'pass the support filter', len(keep), flush=True)
found = []
t0 = time.monotonic()
for w in keep:
    e, Xh = initial_field(w)
    src = balance_input([], Xh, w)
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False, dir=HERE) as f:
        f.write(src); path = f.name
    try:
        out = subprocess.run(['/usr/bin/Singular', '-q', path], capture_output=True, text=True, timeout=8,
                             stdin=subprocess.DEVNULL).stdout.strip().replace('\n', ' ')
    except subprocess.TimeoutExpired:
        out = 'TIMEOUT'
    Path(path).unlink()
    if not out.startswith('NOBALANCE'):
        found.append((tuple(int(x) for x in w), e, out))
        print(tuple(int(x) for x in w), 'e', e, out, flush=True)
print('directions with a balance of X alone (or undecided):', len(found), 'time', round(time.monotonic() - t0, 1))
