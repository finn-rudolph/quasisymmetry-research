# Last updated 2026-11-26 10:53 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 1 (plane form, sliced): over which (h0, g0) does the wt-boundary of (ii-a)'s chart-N rows
(stage S; generator call as in top_wt.py; exact over Q) have a component of projective dimension >= 2?
Slice the wt-homogeneous top-form ideal by two random wt-homogeneous forms of weight 2 and dehomogenise by a random
form of weight 4 set to 1: a projective component of dimension >= 2 over (h0, g0) meets the slice, one of dimension
<= 1 generically does not. Eliminate the unknowns (Singular, Q[a2v, a3v, s1v, nr2, nr3, h0, g0]): the result is the
locus (up to the genericity of the slice: CLAIM-level for components that a random slice could miss).
With SPEC = h0=1 (third argument) the generator runs on the line h0 = 1 (g0 the only parameter): cheaper.
usage: swarm/sw run M98 swarm/M98/prior/top_slice.py STAGE SEED [SPEC]"""
import sys, os, runpy, time, random
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib.singular import run, emit
stage, seed = sys.argv[1], int(sys.argv[2])
spec = sys.argv[3] if len(sys.argv) > 3 else 'plane'
scr = os.environ.get('M98_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/48fc6826-e43d-49cf-a97f-554905bb1907/scratchpad/m98')
sys.argv = ['chart72Q.py', '--spec', spec, '--chart', 'N', '--ratio', '1', '--stage', stage, '--outdir', scr,
            '--out', 'm98_N%s_%s' % (stage, spec.replace('=', ''))]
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
R = random.Random(seed)
r_ = lambda: R.randint(-30, 30) or 1
w2 = ['a2v', 'nr3', 's1v^2', 's1v*nr2', 'nr2^2']
w4 = ['a3v', 'a2v^2', 'a2v*nr3', 'nr3^2', 'a2v*s1v^2', 'a2v*s1v*nr2', 'a2v*nr2^2', 'nr3*s1v^2', 'nr3*s1v*nr2',
      'nr3*nr2^2', 's1v^4', 's1v^3*nr2', 's1v^2*nr2^2', 's1v*nr2^3', 'nr2^4']
L1 = '+'.join('(%d)*%s' % (r_(), m) for m in w2)
L2 = '+'.join('(%d)*%s' % (r_(), m) for m in w2)
L3 = '+'.join('(%d)*%s' % (r_(), m) for m in w4) + '-1'
pv = 'h0, g0' if spec == 'plane' else ('g0' if spec == 'h0=1' else 'h0')
code = ('ring r = 0, (a2v, a3v, s1v, nr2, nr3, %s), dp;' % pv + '\nideal I = %s,\n%s,\n%s,\n%s;\n'
        'ideal E = eliminate(I, a2v*a3v*s1v*nr2*nr3);\n' % (',\n'.join(rows), L1, L2, L3))
code += 'ideal F = std(E);\n' + emit('elim', 'string(F)')
code += 'LIB "primdec.lib";\nlist L = minAssGTZ(F); int i; string ss = "";\n' \
        'for (i = 1; i <= size(L); i++) { ss = ss + string(std(L[i])) + " ;; "; }\n' + emit('comp', 'ss')
t1 = time.time()
r = run(code, timeout=1200, max_rss_gb=2.0)
print('== top_slice.py stage %s seed %d spec %s: %d rows; slice L1 = %s; L2 = %s' % (stage, seed, spec, len(rows), L1, L2))
if not r.ok:
    print('   Singular: no answer (%s): unfinished' % r.reason)
    sys.exit(3)
print('   eliminant ideal in Q[h0, g0]: %s' % r.values['elim'][:600])
print('   its minimal primes: %s' % r.values['comp'][:600])
print('   [%.0f s]' % (time.time() - t1))
