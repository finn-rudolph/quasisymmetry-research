# Last updated 2026-11-26 10:38 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1 (Gamma): do ALL wt-top forms of (ii-a)'s chart-N rows (stage S, (h0, g0) symbolic,
exact over Q; generator call as in top_wt.py) vanish on Gamma = {nr2 = s1v = 0, 3 h0 a3v + 2 a2v^2 = 0} for every
(h0, g0)? Substitution nr2 = s1v = 0, a3v = -2 a2v^2/(3 h0) (times (3 h0)^deg), python-flint.
usage: swarm/sw run M98 swarm/M98/prior/gamma_check.py STAGE"""
import sys, os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import fmpq_mpoly_ctx, Ordering, fmpq
stage = sys.argv[1]
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
sys.argv = ['chart72Q.py', '--spec', 'plane', '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_plane' % stage]
G = runpy.run_path(os.path.join(ROOT, 'swarm', 'M83', 'work', 'chart72Q.py'), run_name='__main__')
polys, names, ctx = G['polys'], G['names'], G['ctx']
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}
ix = {n: i for i, n in enumerate(names)}
K = fmpq_mpoly_ctx.get(['a2v', 'nr3', 'h0', 'g0'], Ordering.lex)
a2v, nr3, h0, g0 = K.gens()
nz = 0
for i, f in enumerate(polys):
    terms = list(zip(f.monoms(), f.coeffs()))
    mw = max(sum(W.get(n, 0) * k for n, k in zip(names, e)) for e, c in terms)
    top = [(e, c) for e, c in terms if sum(W.get(n, 0) * k for n, k in zip(names, e)) == mw]
    da = max(e[ix['a3v']] for e, c in top)
    q = K.from_dict({})
    for e, c in top:
        if e[ix['nr2']] or e[ix['s1v']]:
            continue
        k = e[ix['a3v']]
        q += c * fmpq((-2) ** k) * (3 * h0) ** (da - k) * a2v ** (e[ix['a2v']] + 2 * k) * nr3 ** e[ix['nr3']] * h0 ** e[ix['h0']] * g0 ** e[ix['g0']]
    if not q.is_zero():
        nz += 1
        print('   row %d: NOT zero on Gamma (%d terms)' % (i, len(q)))
print('== gamma_check.py stage %s: %d rows; %d do not vanish on Gamma for all (h0, g0)' % (stage, len(polys), nz))
