# Last updated 2026-11-26 10:20 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1 (control): dimension of the wt-boundary of (ii-a)'s chart-N rows at single points
(h0, g0), exact over Q: the ideal of the wt-top forms (generator call as in top_wt.py, specialised at the point) in
Q[a2v, a3v, s1v, nr2, nr3] (affine cone; projective dimension = dim - 1), its minimal primes of maximal dimension,
and the same with nr2 added. Points on g0 = 2h0 and off it (among them M85's genuine special values t = 6, 27/5, 2/3
on g0 = 6). Singular std / minAssGTZ through qslib.singular.
usage: swarm/sw run M98 swarm/M98/prior/top_dim.py STAGE h0,g0 [h0,g0 ...]"""
import sys, os, runpy, time
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import fmpq
from qslib.singular import run, emit
stage, pts = sys.argv[1], sys.argv[2:]
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
sys.argv = ['chart72Q.py', '--spec', 'plane', '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_plane' % stage]
G = runpy.run_path(os.path.join(ROOT, 'swarm', 'M83', 'work', 'chart72Q.py'), run_name='__main__')
polys, names, ctx = G['polys'], G['names'], G['ctx']
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}
ix = {n: i for i, n in enumerate(names)}


def wdeg(e):
    return sum(W.get(n, 0) * k for n, k in zip(names, e))


tops = []
for f in polys:
    terms = list(zip(f.monoms(), f.coeffs()))
    mw = max(wdeg(e) for e, c in terms)
    tops.append(ctx.from_dict({e: c for e, c in terms if wdeg(e) == mw}))
print('== top_dim.py stage %s: %d rows' % (stage, len(tops)), flush=True)
for pt in pts:
    h, g = (Fraction(x) for x in pt.split(','))
    at = {ix['h0']: fmpq(h.numerator, h.denominator), ix['g0']: fmpq(g.numerator, g.denominator)}
    rows = [str(f.subs(at)) for f in tops]
    rows = [r for r in rows if r != '0']
    code = ('LIB "primdec.lib";\nring r = 0, (a2v, a3v, s1v, nr2, nr3), dp;\nideal I = %s;\nideal G = std(I);\n'
            'ideal G2 = std(I + nr2);\n' % ',\n'.join(rows))
    code += emit('d', 'string(dim(G)) + " " + string(dim(G2))')
    code += ('list L = minAssGTZ(G); int i; string s = ""; ideal pq;\n'
             'for (i = 1; i <= size(L); i++) { pq = std(L[i]); if (dim(pq) >= dim(G) - 0) { s = s + "[" + string(dim(pq)) + "] " + string(pq) + " ;; "; } }\n'
             + emit('comp', 's'))
    t1 = time.time()
    r = run(code, timeout=600, max_rss_gb=2.0)
    if not r.ok:
        print('   (h0, g0) = (%s): Singular no answer (%s): unfinished' % (pt, r.reason), flush=True)
        continue
    d, d2 = r.values['d'].split()
    print('   (h0, g0) = (%s)%s: dim of the affine top-form cone %s (projective %d); with nr2 = 0: %s; [%.0f s]'
          % (pt, '  [g0 = 2h0]' if g == 2 * h else '', d, int(d) - 1, d2, time.time() - t1), flush=True)
    for comp in r.values['comp'].split(' ;; '):
        if comp.strip():
            print('      top-dimensional prime: %s' % comp.strip()[:200])
