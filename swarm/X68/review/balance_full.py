"""For the directions where the flow X alone has a balance (balance_control output), add the initial forms of
N_1..N_K (the level-4 conditions) and test again. A survivor = a direction where an algebraic non-stationary orbit of
(R4) could reach infinity at leading order (at X64's seed-64 constants mod 65537, W fixed)."""
import re, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
CTRL = sys.argv[1]; K = int(sys.argv[2]) if len(sys.argv) > 2 else 8
sys.argv = [sys.argv[0], str(K), '1', '8']
src_text = open(Path(__file__).with_name('balance_test.py')).read()
exec(compile(src_text[:src_text.index("W = np.array(")], 'balance_test_pre', 'exec'))
dirs = [tuple(int(x) for x in m.group(1).split(',')) for m in
        (re.match(r'^\(([-0-9, ]+)\) e', l) for l in open(CTRL)) if m]
print('directions with a balance of X alone:', len(dirs), 'K', K, flush=True)
count = {}
for w in dirs:
    w = np.array(w)
    forms = [initial(E, C, w) for E, C in polys]
    sizes = [len(c) for _, c in forms]
    if min(sizes) < 2:
        out = 'NOBALANCE (a monomial initial form)'
    else:
        e, Xh = initial_field(w)
        src = balance_input(forms, Xh, w)
        with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False, dir=HERE) as f:
            f.write(src); path = f.name
        try:
            out = subprocess.run(['/usr/bin/Singular', '-q', path], capture_output=True, text=True, timeout=30,
                                 stdin=subprocess.DEVNULL).stdout.strip().replace('\n', ' ')
        except subprocess.TimeoutExpired:
            out = 'TIMEOUT'
        Path(path).unlink()
    key = out.split()[0]
    count[key] = count.get(key, 0) + 1
    print(tuple(int(x) for x in w), 'initial-form sizes', sizes, '->', out, flush=True)
print('result counts', count)
