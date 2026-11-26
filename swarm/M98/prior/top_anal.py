# Last updated 2026-11-26 10:20 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1: with (h0, g0) symbolic, for which (h0, g0) do ALL wt-top forms of (ii-a)'s chart-N
rows (stage S) vanish on a surface {nr2 = 0, a3v = c a2v^2} (s1v, nr3 free)? (U34: at (h0, g0) = (3, 6) the
two-dimensional boundary components of a3vwt, utT, vtT are {nr2 = 0 at top, a3v = -(2/9) a2v^2}, M86 referee.)
Exact over Q: top forms by swarm/M98/prior/top_wt.py's rule (same generator call), substitution in python-flint,
coefficients w.r.t. (a2v, s1v, nr3) are polynomials in (c, h0, g0); their common zeros by Singular (minAssGTZ over Q).
Second part: P(c = -2/(3 h0)) for every coefficient P, factored (does g0 - 2h0 divide all of them?).
usage: swarm/sw run M98 swarm/M98/prior/top_anal.py STAGE"""
import sys, os, runpy, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from qslib.singular import run, emit
stage = sys.argv[1]
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
os.makedirs(scr, exist_ok=True)
t0 = time.time()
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
K = fmpq_mpoly_ctx.get(['a2v', 's1v', 'nr3', 'c', 'h0', 'g0'], Ordering.lex)
a2v, s1v, nr3, c, h0, g0 = K.gens()
img = [K.from_dict({}) for _ in names]
img[ix['h0']], img[ix['g0']] = h0, g0
img[ix['a2v']], img[ix['a3v']], img[ix['s1v']], img[ix['nr3']] = a2v, c * a2v ** 2, s1v, nr3
img[ix['nr2']] = K.from_dict({})
for n in names:
    if n not in ('h0', 'g0', 'a2v', 'a3v', 's1v', 'nr2', 'nr3'):
        assert all(e[ix[n]] == 0 for f in tops for e in f.monoms()), n
coefs = {}
nzero = 0
for i, f in enumerate(tops):
    gq = f.compose(*img, ctx=K)
    if gq.is_zero():
        nzero += 1
        continue
    for e, co in zip(gq.monoms(), gq.coeffs()):
        key = (i, e[0], e[1], e[2])
        coefs.setdefault(key, {})
        ee = (0, 0, 0, e[3], e[4], e[5])
        coefs[key][ee] = coefs[key].get(ee, fmpq(0)) + co
P = [K.from_dict(d) for d in coefs.values()]
P = [p for p in P if not p.is_zero()]
print('== top_anal.py stage %s: %d rows, %d top forms vanish identically on {nr2 = 0, a3v = c a2v^2}; %d coefficient '
      'polynomials in (c, h0, g0); %.1f s' % (stage, len(tops), nzero, len(P), time.time() - t0), flush=True)
# part 2: c = -2/(3 h0)
res = []
for p in P:
    dc = p.degrees()[3]
    q = K.from_dict({})
    for e, co in zip(p.monoms(), p.coeffs()):
        k = e[3]
        # c^k -> (-2)^k (3 h0)^(dc - k)
        q += co * fmpq((-2) ** k) * (3 * h0) ** (dc - k) * h0 ** e[4] * g0 ** e[5]
    res.append(q)
zero = sum(1 for q in res if q.is_zero())
print('   part 2: P(c = -2/(3 h0)) * (3 h0)^deg_c: %d of %d are zero' % (zero, len(res)), flush=True)
facs = {}
for q in res:
    if q.is_zero():
        continue
    _, fl = q.factor()
    for fa, m in fl:
        s = str(fa)
        facs[s] = facs.get(s, 0) + 1
nonzero = len(res) - zero
print('   factors of the non-zero ones (factor: in how many of the %d):' % nonzero)
for s, n in sorted(facs.items(), key=lambda x: -x[1])[:12]:
    print('     %4d  %s' % (n, s[:120]))
# part 1: Singular minimal primes of the coefficient ideal in (c, h0, g0)
gens = ',\n'.join(str(p) for p in P)
code = ('LIB "primdec.lib";\nring r = 0, (c, h0, g0), dp;\nideal I = %s;\nideal G = std(I);\n' % gens)
code += emit('dimI', 'string(dim(G))')
code += ('list L = minAssGTZ(G); int i; string s = ""; ideal pq;\n'
         'for (i = 1; i <= size(L); i++) { pq = std(L[i]); s = s + "[" + string(dim(pq)) + "] " + string(pq) + " ;; "; }\n'
         + emit('comp', 's'))
code += 'ideal E = eliminate(G, c);\n' + emit('elim', 'string(E)')
t1 = time.time()
r = run(code, timeout=1200, max_rss_gb=2.0)
if not r.ok:
    print('   Singular: no answer (%s): unfinished' % r.reason)
    sys.exit(3)
v = r.values
print('   part 1: ideal of the coefficients in Q[c, h0, g0]: dim %s (3 = the surface exists everywhere)' % v['dimI'])
print('   elimination of c: %s' % v['elim'][:400])
for comp in v['comp'].split(' ;; '):
    if comp.strip():
        print('   minimal prime: %s' % comp.strip()[:300])
print('   [Singular %.0f s; total %.0f s]' % (time.time() - t1, time.time() - t0))
