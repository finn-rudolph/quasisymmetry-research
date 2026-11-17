"""M38 ana: summary of search.py outputs.  Usage: sw run M38 ana.py runs/a.npz [runs/b.npz ...] [--top 15] [--fmax 1e-6]"""
import sys
import numpy as np

files = [f for f in sys.argv[1:] if f.endswith('.npz')]
top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 15
rows = []
for fn in files:
    d = np.load(fn, allow_pickle=True)
    n = len(d['f'])
    for i in range(n):
        rows.append(dict(file=fn, i=i, **{k: d[k][i] for k in d.files if k not in ('args', 'P', 'qn', 'X5') and len(d[k]) == n}))
f = np.array([r['f'] for r in rows]); st = np.array([str(r['status']) for r in rows])
print('%d runs from %d files; status: %s' % (len(rows), len(files), {s: int((st == s).sum()) for s in np.unique(st)}))
lf = np.log10(np.maximum(f, 1e-300))
edges = [-np.inf, -12, -10, -9, -8, -7, -6, -5, -4, -3, -2, 0, np.inf]
print('log10 f histogram: ' + ' '.join('(%s,%s]:%d' % (edges[j], edges[j + 1], int(((lf > edges[j]) & (lf <= edges[j + 1])).sum())) for j in range(len(edges) - 1)))
for s_ in np.unique(st):
    m = st == s_
    aa = np.array([abs(r['a']) for r in rows])[m]; hh = np.array([r['H'] for r in rows])[m]
    print('  %-7s n %4d | median f %.1e | a: %.2g..%.2g (median %.2g) | |H|: %.2g..%.2g' % (s_, m.sum(), np.median(f[m]), aa.min(), aa.max(), np.median(aa), hh.min(), hh.max()))
conv = np.isin(st, ['locmin', 'stall', 'zero'])
print('converged (locmin/stall/zero): %d; median f %.2e, min %.2e' % (conv.sum(), np.median(f[conv]) if conv.any() else np.nan, f[conv].min() if conv.any() else np.nan))
o = np.argsort(f)
for i in o[:top]:
    r = rows[i]
    print(' f %.3e %-6s grel %.0e it %5d | a %7.3f G0 %+8.3f W0 %+10.3g |H| %6.2f |Q| %5.2f om %+6.2f |p| %8.0f | w=W0/H^3 %+.2e g=G0/H %+.2e | %s #%d'
          % (r['f'], r['status'], r.get('grel', np.nan), r['it'], abs(r['a']), np.real(r['G0']), np.real(r['W0']), r['H'], r['Q'], np.real(r['om']), r['pmax'],
             np.real(r['W0']) / r['H'] ** 3, np.real(r['G0']) / r['H'], r['file'].split('/')[-1], r['i']))
