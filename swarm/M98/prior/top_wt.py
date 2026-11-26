# Last updated 2026-11-26 10:20 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check: the wt-top forms of (ii-a)'s chart-N rows with (h0, g0) SYMBOLIC, exact over Q.
Rows: swarm/M83/work/chart72Q.py (M83's exact copy of M72's chart generator) run in-process with
  --spec plane --chart N --ratio 1 --stage S
(the same generator call as M83's rows on g0 = 6, here without --line). wt = (2, 4, 1, 1, 2) on (a2v, a3v, s1v, nr2, nr3)
(M72's weights, M83 Sec. 8.3); the top form of a row is its part of maximal wt-weight (the boundary tau = 0 of every
wt-chart, M83's units a3vwt, a2vwt, nr2wt, nr3wt).
Writes the top forms as text (one per line, Singular syntax) to OUT.
usage: swarm/sw run M98 swarm/M98/prior/top_wt.py STAGE OUT"""
import sys, os, runpy, time, json, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
stage, out = sys.argv[1], sys.argv[2]
scr = os.path.dirname(os.path.abspath(out))
t0 = time.time()
sys.argv = ['chart72Q.py', '--spec', 'plane', '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_plane' % stage]
G = runpy.run_path(os.path.join(ROOT, 'swarm', 'M83', 'work', 'chart72Q.py'), run_name='__main__')
polys, names = G['polys'], G['names']
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}
allowed = set(W) | {'h0', 'g0'}
tops, info = [], []
for f in polys:
    terms = list(zip(f.monoms(), f.coeffs()))
    for e, c in terms:
        for n, k in zip(names, e):
            if k:
                assert n in allowed, n
    def w(e):
        return sum(W.get(n, 0) * k for n, k in zip(names, e))
    mw = max(w(e) for e, c in terms)
    top = [(e, c) for e, c in terms if w(e) == mw]
    s = ' + '.join('(%s)%s' % (c, ''.join('*%s^%d' % (n, k) for n, k in zip(names, e) if k)) for e, c in top)
    tops.append(s)
    info.append((mw, len(terms), len(top)))
txt = '\n'.join(tops) + '\n'
open(out, 'w').write(txt)
print('== top_wt.py stage %s: %d rows; target %s; rows sha256 of the top forms %s; %.1f s' %
      (stage, len(polys), str(G['target'])[:80], hashlib.sha256(txt.encode()).hexdigest()[:16], time.time() - t0))
for i, (mw, n, nt) in enumerate(info):
    print('   row %2d: wt-degree %2d, %5d terms, top form %4d terms' % (i, mw, n, nt))
