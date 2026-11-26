# Last updated 2026-11-26 10:53 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1 (plane form): the wt-top forms of (ii-a)'s chart-N rows at stage S with (h0, g0) as ring
variables, exact over Q (generator call as in top_wt.py): minimal primes of the ideal in Q[h0, g0, a2v, a3v, s1v, nr2,
nr3] with their dimension and their image in the (h0, g0)-plane (elimination of the unknowns). Over a generic point
the fibre (affine cone) has dimension 2, so dominating components have dimension 4; a component of dimension 4 over a
curve has fibres of dimension 3 (a projective surface at infinity). Singular minAssGTZ through qslib.singular.
usage: swarm/sw run M98 swarm/M98/prior/top_plane.py STAGE"""
import sys, os, runpy, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib.singular import run, emit
stage = sys.argv[1]
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
sys.argv = ['chart72Q.py', '--spec', 'plane', '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_plane' % stage]
G = runpy.run_path(os.path.join(ROOT, 'swarm', 'M83', 'work', 'chart72Q.py'), run_name='__main__')
polys, names, ctx = G['polys'], G['names'], G['ctx']
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}


def wdeg(e):
    return sum(W.get(n, 0) * k for n, k in zip(names, e))


rows = []
for f in polys:
    terms = list(zip(f.monoms(), f.coeffs()))
    mw = max(wdeg(e) for e, c in terms)
    rows.append(str(ctx.from_dict({e: c for e, c in terms if wdeg(e) == mw})))
code = ('LIB "primdec.lib";\nring r = 0, (a2v, a3v, s1v, nr2, nr3, h0, g0), dp;\nideal I = %s;\n'
        'ideal G = std(I);\n' % ',\n'.join(rows))
code += emit('dimI', 'string(dim(G))')
code += ('list L = minAssGTZ(G); int i; string ss = ""; ideal pq; ideal el;\n'
         'for (i = 1; i <= size(L); i++) { pq = std(L[i]); el = eliminate(pq, a2v*a3v*s1v*nr2*nr3); '
         'ss = ss + "[" + string(dim(pq)) + "] image: " + string(el) + " || prime: " + string(pq) + " ;; "; }\n'
         + emit('comp', 'ss'))
t1 = time.time()
r = run(code, timeout=1500, max_rss_gb=2.5)
print('== top_plane.py stage %s: %d rows' % (stage, len(rows)))
if not r.ok:
    print('   Singular: no answer (%s): unfinished' % r.reason)
    sys.exit(3)
print('   dim of the ideal: %s; [%.0f s]' % (r.values['dimI'], time.time() - t1))
for comp in r.values['comp'].split(' ;; '):
    if comp.strip():
        print('   %s' % comp.strip()[:300])
