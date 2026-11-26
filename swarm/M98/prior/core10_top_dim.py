# Last updated 2026-11-26 10:53 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 4 ((i) side): dimension of the B-boundary of CORE10's stage-9 core (core[0..4], read
through swarm/M46/m46lib.py, sha256-pinned; B = (2, 4, 1, 3, 2) on (s1v, s2v, nr2, nr3, ni2), M42/M46's weight at
infinity) at rational points (h0, g0, s0), exact over Q: the ideal of the five B-top forms (affine cone; projective
dimension = dim - 1), its top-dimensional minimal primes, and the dimension with nr2 = nr3 = 0 added. Does the
boundary jump on g0 = 2h0 as (ii-a)'s does (test 1)? Singular through qslib.singular.
usage: swarm/sw run M98 swarm/M98/prior/core10_top_dim.py h0,g0,s0 [...]"""
import sys, os, time
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46'))
import m46lib
from qslib.singular import run, emit
X = m46lib.X
core = m46lib.load_core('stage9')
print('== core10_top_dim.py: %d stage-9 rows, x = %s, B = %s' % (len(core), X, m46lib.B), flush=True)
tops = []
for q in core:
    d, lay = m46lib.layers(q)
    tops.append(lay[0])
for pt in sys.argv[1:]:
    h, g, s = (Fraction(v) for v in pt.split(','))
    rows = []
    for top in tops:
        terms = []
        for e, cp in top.items():
            c = sum(Fraction(co) * h ** a[0] * g ** a[1] * s ** a[2] for a, co in cp.items())
            if c:
                terms.append('(%s)%s' % (c, ''.join('*%s^%d' % (n, k) for n, k in zip(X, e) if k)))
        rows.append(' + '.join(terms) if terms else '0')
    code = ('LIB "primdec.lib";\nring r = 0, (%s), dp;\nideal I = %s;\nideal G = std(I);\nideal G2 = std(I + ideal(nr2, nr3));\n'
            % (','.join(X), ',\n'.join(rows)))
    code += emit('d', 'string(dim(G)) + " " + string(dim(G2))')
    code += ('list L = minAssGTZ(G); int i; string ss = ""; ideal pq;\n'
             'for (i = 1; i <= size(L); i++) { pq = std(L[i]); ss = ss + "[" + string(dim(pq)) + "] " + string(pq) + " ;; "; }\n'
             + emit('comp', 'ss'))
    t1 = time.time()
    r = run(code, timeout=600, max_rss_gb=2.0)
    if not r.ok:
        print('   (h0, g0, s0) = (%s): Singular no answer (%s): unfinished' % (pt, r.reason), flush=True)
        continue
    d, d2 = r.values['d'].split()
    print('   (h0, g0, s0) = (%s)%s: dim of the affine B-top cone %s (projective %d); with nr2 = nr3 = 0: %s [%.0f s]'
          % (pt, '  [g0 = 2h0]' if g == 2 * h else '', d, int(d) - 1, d2, time.time() - t1), flush=True)
    for comp in r.values['comp'].split(' ;; '):
        if comp.strip():
            print('      minimal prime: %s' % comp.strip()[:220])
