# Last updated 2026-11-26 10:52 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1 (census): on the line h0 = 1, at every g0 in F_p^*, the dimension of the wt-boundary of
(ii-a)'s chart-N rows at stage S (top forms as in top_wt.py, reduced mod p): affine cone dimension (projective + 1).
Lists the g0 where it differs from the generic value. A census mod one small prime: CLAIM (K54: blind to what a small
prime misses; a rational line g0 = c h0 shows up at g0 = c mod p).
usage: swarm/sw run M98 swarm/M98/prior/top_scan.py STAGE P [H0]   (H0: the fixed value of h0, default 1)"""
import sys, os, runpy, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib.singular import run, emit
stage, p = sys.argv[1], int(sys.argv[2])
h0v = sys.argv[3] if len(sys.argv) > 3 else '1'
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
sys.argv = ['chart72Q.py', '--spec', 'h0=%s' % h0v, '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_h0%s' % (stage, h0v)]
G = runpy.run_path(os.path.join(ROOT, 'swarm', 'M83', 'work', 'chart72Q.py'), run_name='__main__')
polys, names, ctx = G['polys'], G['names'], G['ctx']
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}
V = ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'g0']
rows = []
for f in polys:
    terms = list(zip(f.monoms(), f.coeffs()))
    mw = max(sum(W.get(n, 0) * k for n, k in zip(names, e)) for e, c in terms)
    out = []
    for e, c in terms:
        if sum(W.get(n, 0) * k for n, k in zip(names, e)) != mw:
            continue
        for n, k in zip(names, e):
            assert k == 0 or n in V, n
        num, den = int(c.p), int(c.q)
        assert den % p, 'denominator divisible by p'
        v = num * pow(den, -1, p) % p
        if v:
            out.append('%d%s' % (v, ''.join('*%s^%d' % (n, k) for n, k in zip(names, e) if k)))
    rows.append('+'.join(out) if out else '0')
code = ('ring r = %d, (a2v, a3v, s1v, nr2, nr3, g0), dp;\nideal I = %s;\nint k; string ss = ""; ideal J;\n'
        'for (k = 1; k < %d; k++) { J = std(subst(I, g0, k)); ss = ss + string(k) + ":" + string(dim(J) - 1) + " "; }\n'
        % (p, ',\n'.join(rows), p)) + emit('scan', 'ss')
t1 = time.time()
r = run(code, timeout=1500, max_rss_gb=2.0)
print('== top_scan.py stage %s, h0 = %s, p = %d: %d rows' % (stage, h0v, p, len(rows)))
if not r.ok:
    print('   Singular: no answer (%s): unfinished' % r.reason)
    sys.exit(3)
vals = dict(tuple(int(x) for x in it.split(':')) for it in r.values['scan'].split())
from collections import Counter
cnt = Counter(vals.values())
gen = cnt.most_common(1)[0][0]
print('   affine cone dimension (generic value %d): %s' % (gen, dict(cnt)))
print('   g0 (mod %d) with another value: %s' % (p, {k: v for k, v in vals.items() if v != gen}))
print('   [%.0f s]' % (time.time() - t1))
