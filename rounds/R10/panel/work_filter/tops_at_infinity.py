"""Filter check (round-10 panel shortlist): joint infinity of (x, h, g, s) for the (AX)(i) system.

For a positive weight vector W on the 8 variables (s1v, s2v, nr2, nr3, ni2, h0, g0, s0), the W-top of a CORE10 row is
its part of maximal W-degree (parameters are variables here, not coefficients).  If the W-tops of a set of rows have
only the trivial common zero (their ideal has finite colength, msolve -g 1 gives a finite vdim), the affine zero set
of the rows has no point at W-infinity, hence is finite (affine and complete).  If the tops have a positive-
dimensional zero set, the test is inconclusive for that W.
usage: .venv/bin/python rounds/R10/panel/work_filter/tops_at_infinity.py p W(8 comma-separated) rows(comma-separated)
Written 2026-11-22 by the panel filter (Claude Opus 5.5).  CLAIM level (mod p, one prime per run)."""
import os, sys, time, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46'))
import m46lib
from qslib.msolve import write_input, run_msolve, UNIT

p = int(sys.argv[1])
W = tuple(int(a) for a in sys.argv[2].split(','))
ROWS = tuple(int(a) for a in sys.argv[3].split(','))
assert len(W) == 8
V = list(m46lib.X) + ['h0', 'g0', 's0']
core = m46lib.load_core('stage10')
tops = []
for j in ROWS:
    full = {}
    for e, cp in core[j].items():
        for a, c in cp.items():
            full[tuple(e) + tuple(a)] = c
    d = max(sum(w * k for w, k in zip(W, m)) for m in full)
    top = {m: c % p for m, c in full.items() if sum(w * k for w, k in zip(W, m)) == d and c % p}
    tops.append(top)
    print('# row %d: %d terms, W-degree %d, top %d terms' % (j, len(full), d, len(top)), flush=True)
work = tempfile.mkdtemp(prefix='tops_', dir=os.environ.get('TMPDIR', '/tmp'))
f = os.path.join(work, 'tops.ms')
write_input(f, tops, p, V)
t0 = time.time()
r = run_msolve(f, mode='g1', timeout=float(os.environ.get('TOPS_TIMEOUT', '600')), threads=int(os.environ.get('TOPS_T', '1')))
dt = time.time() - t0
if not r.answer.ok:
    print('RESULT W=%s rows=%s: NO ANSWER (%s) after %.0f s' % (W, ROWS, r.answer.reason[:80], dt))
elif r.answer.status == UNIT:
    print('RESULT W=%s rows=%s: unit ideal?? (tops are homogeneous: should not happen) %.1f s' % (W, ROWS, dt))
else:
    vd = r.answer.vdim()
    print('RESULT W=%s rows=%s: vdim %s (%s) %.1f s' % (W, ROWS, vd,
          'only the trivial zero: no point at W-infinity' if vd is not None else
          'positive-dimensional zero set at infinity: inconclusive', dt))
