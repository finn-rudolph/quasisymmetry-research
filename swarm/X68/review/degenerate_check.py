"""X68 referee: in balance_test.py a NOBALANCE verdict forces lambda != 0 (lam*mu = 1), so it excludes only
non-degenerate ends. A degenerate end at weight w has a point c of the torus with in_w(N_k)(c) = 0 for all k and
Yhat_i(c) = 0 for all i (the leading part of X vanishes there; the true shift is larger). This script tests, for the
directions given, whether that set is empty (UNIT: no degenerate end at leading order either) or not.
usage: degenerate_check.py w1;w2;...   (w as comma-separated integers)"""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np
dirs = [tuple(int(x) for x in s.split(',')) for s in sys.argv[1].split(';')]
sys.argv = [sys.argv[0], '8', '1', '8']
src_text = open(Path(__file__).with_name('balance_test.py')).read()
exec(compile(src_text[:src_text.index("W = np.array(")], 'balance_test_pre', 'exec'))
for w in dirs:
    w = np.array(w)
    forms = [initial(E, C, w) for E, C in polys]
    e, Xh = initial_field(w)
    lines = ['ring r=65537,(%s,z),dp;' % ','.join(names), 'option(redSB);']
    eqs = [poly_str(E, C) for E, C in forms] + ['z*%s-1' % '*'.join(names)]
    eqs += [poly_str(E, C, shift=False) for E, C in Xh if len(E)]
    lines.append('ideal I=%s;' % ',\n'.join(eqs))
    lines += ['ideal G=std(I);',
              'if (size(G)==1 and deg(G[1])==0) {print("UNIT (no degenerate end)");} '
              'else {print("NONEMPTY dim "+string(dim(G)));}', 'quit;']
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False, dir=HERE) as f:
        f.write('\n'.join(lines) + '\n'); path = f.name
    try:
        out = subprocess.run(['/usr/bin/Singular', '-q', path], capture_output=True, text=True, timeout=120,
                             stdin=subprocess.DEVNULL).stdout.strip().replace('\n', ' ') or 'EMPTY OUTPUT'
    except subprocess.TimeoutExpired:
        out = 'TIMEOUT 120 s'
    Path(path).unlink()
    print(tuple(int(x) for x in w), 'e', e, '->', out, flush=True)
