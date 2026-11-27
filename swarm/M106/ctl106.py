"""M106 prior-art check: positive controls of the weighted path. For each point input (stage L chart AN of model J at
fixed (h, s), g1 an unknown; gen106.py --point), run msolve in DRL and in the Kummer form (k3v1, k3v3, k4v4, zg0) ->
(3, 2, 4, 16) with exact linear algebra (-l 2) and print both vdims: a non-empty zero-dimensional point must give
vdim_weighted = vdim_plain x 3 x 2 x 4 x 16 = 384 x vdim_plain (K70, Controls); an empty one [1] in both.
Last updated 2026-11-26 21:22 by the prior-art check of M106 (Claude Opus 5.5)

usage: swarm/sw run M106 swarm/M106/ctl106.py IN.ms [IN.ms ...]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from qslib import msolve

W = {'k3v1': 3, 'k3v3': 2, 'k4v4': 4, 'zg0': 16}
for src in sys.argv[1:]:
    P = msolve.parse_input(open(src).read(), src)
    assert P.report.ok, P.report.summary()
    names = list(P.variables)
    K = [W.get(v, 1) for v in names]
    pw = []
    for f in P.polys:
        d = {}
        for e, c in f.items():
            e2 = tuple(x * k for x, k in zip(e, K))
            d[e2] = (d.get(e2, 0) + c) % P.char
        pw.append(d)
    dst = src[:-3] + '_w324g16.ms'
    info = msolve.write_input(dst, pw, P.char, variables=names, keep_unused=True)
    out = []
    for fn in (src, dst):
        r = msolve.run_msolve(fn, fn[:-3] + '.answer', timeout=600, mode='g2', threads=2, linalg=2)
        a = r.answer
        if not a.ok:
            out.append('NO ANSWER (%s)' % a.reason)
        elif a.is_unit:
            out.append('[1]')
        else:
            out.append('vdim %s' % a.vdim())
    print('%s: plain %s | weighted %s (sha256 %s / %s)' % (os.path.basename(src), out[0], out[1],
                                                         P.sha256[:12] if hasattr(P, 'sha256') else '-',
                                                         info.sha256[:12]), flush=True)
