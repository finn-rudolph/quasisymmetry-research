"""M60: raw (AX)(i) conditions of nominal stage <= L from M31's exporter qexp (exact over Q), dumped as JSON.

usage: swarm/M60/run.sh swarm/M60/exp60.py L h0 g0 s0 out.json [p]   (h0, g0, s0: 'sym' or a rational)
  with p: the mod-p copy qexp_p (same algorithm, coefficients in F_p; far less memory)
The dump has qexp's format (qexp.load reads it).  Large: write it to the scratch directory, not into git.
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
L = int(sys.argv[1]); h0, g0, s0 = sys.argv[2:5]; out = sys.argv[5]
if len(sys.argv) > 6:
    import qexp_p as qexp
    qexp.PRIME = int(sys.argv[6])
else:
    import qexp
t0 = time.time()
E = qexp.QEng(L, h0, g0, s0, verbose=True)
for w in range(5, L + 1):
    E.solve_stage(w)
vs = E.dump(out, extra=dict(h0=h0, g0=g0, s0=s0))
print('EXPORTED L=%d (%s,%s,%s): %d conditions, %d variables, %.1fs -> %s' % (
    L, h0, g0, s0, len(E.conditions), len(vs), time.time() - t0, out), flush=True)
