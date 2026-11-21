"""M62: run M31's exporter qexp (swarm/M31/qexp.py, unchanged, imported) and write its conditions with qexp's own
QEng.dump (JSON).  Same calls as qexp.py's __main__ (QEng(L, h0, g0, s0, n2zero); solve_stage(5..L); dump), but the
output goes to a path of ours instead of swarm/M31/runs/.

usage: qexp_dump.py L h0 g0 s0 n2zero(0|1) out.json
"""
import sys, os, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp    # noqa: E402

L, h0, g0, s0, n2, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6]
t0 = time.time()
print('qexp %s sha256 %s' % (os.path.relpath(qexp.__file__, ROOT), hashlib.sha256(open(qexp.__file__, 'rb').read()).hexdigest()))
E = qexp.QEng(L, h0, g0, s0, n2zero=bool(n2), verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
vs = E.dump(out, extra=dict(h0=h0, g0=g0, s0=s0, n2zero=n2))
print('qexp QEng(%d, %s, %s, %s, n2zero=%d): %d conditions, stage counts %s, pending %s; variables %s' % (
    L, h0, g0, s0, n2, len(E.conditions), {w: sum(1 for c in E.conditions if c[0] == w) for w in range(5, L + 1)},
    E.pending, vs))
print('wrote %s sha256 %s (%.1fs)' % (out, hashlib.sha256(open(out, 'rb').read()).hexdigest(), time.time() - t0))
