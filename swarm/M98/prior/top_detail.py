# Last updated 2026-11-26 10:20 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1 (detail): the wt-top forms of (ii-a)'s chart-N rows (stage S, (h0, g0) symbolic, exact
over Q; generator call as in top_wt.py) restricted to nr2 = 0, written as polynomials in (a2v, a3v, s1v, nr3) with
coefficients factored; then each restricted top form reduced by a3v -> -2 a2v^2/(3 h0) and by a3v -> -4 a2v^2/(3 g0)
(the two forms of U34's relation that agree on g0 = 2h0), factored. Which rows carry the factor 2h0 - g0?
usage: swarm/sw run M98 swarm/M98/prior/top_detail.py STAGE"""
import sys, os, runpy, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import fmpq_mpoly_ctx, Ordering, fmpq
stage = sys.argv[1]
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
t0 = time.time()
sys.argv = ['chart72Q.py', '--spec', 'plane', '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_plane' % stage]
G = runpy.run_path(os.path.join(ROOT, 'swarm', 'M83', 'work', 'chart72Q.py'), run_name='__main__')
polys, names, ctx, labels = G['polys'], G['names'], G['ctx'], G['res']['kept_labels']
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}
ix = {n: i for i, n in enumerate(names)}
K = fmpq_mpoly_ctx.get(['a2v', 'a3v', 's1v', 'nr3', 'h0', 'g0'], Ordering.lex)
a2v, a3v, s1v, nr3, h0, g0 = K.gens()
Z = K.from_dict({})
img = [Z for _ in names]
for n in ('a2v', 'a3v', 's1v', 'nr3', 'h0', 'g0'):
    img[ix[n]] = K.gens()[['a2v', 'a3v', 's1v', 'nr3', 'h0', 'g0'].index(n)]


def wdeg(e):
    return sum(W.get(n, 0) * k for n, k in zip(names, e))


def show(q):
    """q in K as a polynomial in (a2v, a3v, s1v, nr3) with factored coefficients in (h0, g0)."""
    grp = {}
    for e, co in zip(q.monoms(), q.coeffs()):
        grp.setdefault(e[:4], {})[(0, 0, 0, 0) + e[4:]] = co
    out = []
    for m, d in sorted(grp.items(), reverse=True):
        cf = K.from_dict(d)
        c0, fl = cf.factor()
        fs = '*'.join('(%s)%s' % (f, '^%d' % k if k > 1 else '') for f, k in fl)
        mon = '*'.join('%s^%d' % (n, k) if k > 1 else n for n, k in zip(('a2v', 'a3v', 's1v', 'nr3'), m) if k) or '1'
        out.append('[%s] %s%s' % (mon, c0, ('*' + fs) if fs else ''))
    return out


print('== top_detail.py stage %s (%d rows; %.1f s)' % (stage, len(polys), time.time() - t0))
for i, f in enumerate(polys):
    terms = list(zip(f.monoms(), f.coeffs()))
    mw = max(wdeg(e) for e, c in terms)
    top = ctx.from_dict({e: c for e, c in terms if wdeg(e) == mw})
    r = top.compose(*img, ctx=K)          # nr2 -> 0
    print('-- row %d (%s), wt-degree %d: top form %d terms, on nr2 = 0: %d terms' % (i, labels[i], mw, len(top), len(r)))
    if r.is_zero():
        continue
    for tag, num, den in (('3h0', -2, 3 * h0), ('3g0', -4, 3 * g0)):
        da = r.degrees()[1]
        q = Z
        for e, co in zip(r.monoms(), r.coeffs()):
            k = e[1]
            q += co * fmpq(num) ** k * den ** (da - k) * a2v ** (e[0] + 2 * k) * s1v ** e[2] * nr3 ** e[3] * h0 ** e[4] * g0 ** e[5]
        if q.is_zero():
            print('   a3v -> %d a2v^2/(%s): ZERO' % (num, tag))
        else:
            c0, fl = q.factor()
            fs = [str(f) for f, k in fl if all(x == 0 for x in f.degrees()[:4])]
            print('   a3v -> %d a2v^2/(%s): non-zero, %d terms; parameter factors: %s' % (num, tag, len(q), ', '.join(fs)))
    if len(r) <= 40:
        for line in show(r):
            print('     ' + line[:220])
