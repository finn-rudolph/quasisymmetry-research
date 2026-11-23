"""M81: summary of points.py's output (item 1).  usage: summarize_points.py POINTS.jsonl [REDO.jsonl ...] > log
(a record of a later file replaces the record of the same index of an earlier one: the redo at higher precision)"""
import sys, json, math
import numpy as np
from collections import Counter

Rd = {}
redo = set()
for k, f in enumerate(sys.argv[1:]):
    for l in open(f):
        r = json.loads(l)
        if k > 0:
            redo.add(r['index'])
        Rd[r['index']] = r
R = [Rd[i] for i in sorted(Rd)]
names = ['core[8]', 'core[5]', 'core[9]', 'core[6]', 'core[17]']
print('# %s: %d records (%d replaced by the redo at higher precision: %s)' % (' '.join(sys.argv[1:]), len(R), len(redo), sorted(redo)))
err = [r for r in R if 'error' in r]
etp = [r for r in R if r.get('et_pass')]
print('E_T certificate (rerun of the referee\'s, 400 bits, box 2^-120): PASS %d of %d; errors %d %s' % (
    len(etp), len(R), len(err), [r['index'] for r in err]))
for r in R:
    if not r.get('et_pass'):
        print('   not certified: index %d %s' % (r['index'], {k: r.get(k) for k in ('et_krawczyk', 'et_margin', 'dist_to_M79', 'mid_real', 'g_excl0', 's_excl0', 'error')}))
for sel, lab in (('+', 'D_ell'), ('-', 'outside D_ell')):
    S = [r for r in etp if r['dell'] == sel]
    ex = [r for r in S if r.get('excluded')]
    print('\n== %s: %d certified E_T points; stage 10 excludes (CORE10 Krawczyk PASS, (nr2, ni2) balls overlap (q/2, -r/2), '
          '>= 1 row with certified sign): %d' % (lab, len(S), len(ex)))
    if not S:
        continue
    print('   CORE10 parametric Krawczyk PASS %d; X radius 2^-rho: %s; largest margin %.2e' % (
        sum(1 for r in S if r.get('c10_krawczyk')), dict(Counter(r.get('c10_rhoX') for r in S)),
        max(r.get('c10_margin', 0) for r in S)))
    print('   elimination start: best candidate residual max %.1e; second candidate residual min %.1e; candidates %d..%d' % (
        max(r['c10_res1'] for r in S), min(r['c10_res2'] for r in S if r.get('c10_res2') is not None),
        min(r['c10_ncand'] for r in S), max(r['c10_ncand'] for r in S)))
    print('   match |nr2 - q/2| / |q/2| max %.1e, |ni2 + r/2| / |r/2| max %.1e; balls overlap at %d' % (
        max(r['match_nr2'] for r in S), max(r['match_ni2'] for r in S), sum(1 for r in S if r.get('match_overlap'))))
    print('   rows with certified sign per point: %s' % dict(Counter(r['certified_rows'] for r in S)))
    L = np.array([[x['log10rel'] for x in r['rows']] for r in S])
    RR = np.array([[x['relrad'] for x in r['rows']] for r in S])
    for i, nm in enumerate(names):
        sg = Counter(r['rows'][i]['sign'] for r in S)
        print('   %-8s signs %s; log10 |f|/f_abs min %.2f median %.2f max %.2f; enclosure radius / f_abs max %.1e' % (
            nm, dict(sg), L[:, i].min(), np.median(L[:, i]), L[:, i].max(), RR[:, i].max()))
    N = L.max(axis=1)          # log10 of the max-norm of the normalised five-row vector
    print('   N = max_i |row_i| / f_abs_i: log10 min %.2f, 1%% %.2f, median %.2f, max %.2f' % (
        N.min(), np.percentile(N, 1), np.median(N), N.max()))
    mn = L.min(axis=1)
    print('   smallest single row per point: log10 min %.2f median %.2f' % (mn.min(), np.median(mn)))
    print('   sign patterns (core[8], [5], [9], [6], [17]): %d distinct; most common %s' % (
        len(set(r['signs'] for r in S)), Counter(r['signs'] for r in S).most_common(4)))
    o = np.argsort(N)[:8]
    print('   the 8 points with the smallest N:')
    for k in o:
        r = S[k]
        g, s = r['g'], r['s']
        print('     index %6d  (g, s) = (%.6f, %.6f)  g s = %.3e  g(g-4+4s) = %.3e  log10 N = %.2f  rows %s  signs %s' % (
            r['index'], g, s, g * s, g * (g - 4 + 4 * s), N[k], ' '.join('%.2f' % x for x in L[k]), r['signs']))
    print('   correlation of log10 N with log10 |g s|: %.2f, with log10 |g (g - 4 + 4 s)|: %.2f, with log10 |s|: %.2f' % (
        np.corrcoef(N, np.log10(np.abs([r['g'] * r['s'] for r in S])))[0, 1],
        np.corrcoef(N, np.log10(np.abs([r['g'] * (r['g'] - 4 + 4 * r['s']) for r in S])))[0, 1],
        np.corrcoef(N, np.log10(np.abs([r['s'] for r in S])))[0, 1]))
    t = [r['time'] for r in S if 'time' in r]
    print('   time per point: median %.1f s, max %.1f s' % (np.median(t), max(t)))
