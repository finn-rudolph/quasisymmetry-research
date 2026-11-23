"""M81: summary of arcs.py's output (item 2).  usage: summarize_arcs.py ARCS.jsonl [ARCS2.jsonl ...] > log
N = max_i |row_i| / f_abs_i (the five informative CORE10 rows, M65's scale), float64 along the arc."""
import sys, json, math
import numpy as np
from collections import Counter

R = []
for f in sys.argv[1:]:
    R += [json.loads(l) for l in open(f)]
names = ['core[8]', 'core[5]', 'core[9]', 'core[6]', 'core[17]']
cov = [r for r in R if 'covered_by' in r]
T = [r for r in R if 'covered_by' not in r]
print('# %s: %d start points; tracked %d, skipped as covered by an earlier arc %d' % (' '.join(sys.argv[1:]), len(R), len(T), len(cov)))
halves = [(r['index'], d, r[d]) for r in T for d in ('plus', 'minus')]
print('half-arcs: %d; end reasons %s' % (len(halves), dict(Counter(a['end'].split(' ')[0] for _, _, a in halves))))
st = [a['steps'] for _, _, a in halves]
print('steps per half-arc: median %d, max %d, total %d; core10 restarts by elimination %d, core10 failures %d' % (
    np.median(st), max(st), sum(st), sum(a.get('nelim', 0) for _, _, a in halves), sum(a.get('nfail', 0) for _, _, a in halves)))
hl = [a['hrange'][0] for _, _, a in halves if 'hrange' in a]; hu = [a['hrange'][1] for _, _, a in halves if 'hrange' in a]
print('h range covered: min %.4f, max %.4f' % (min(hl), max(hu)))
# global minimum of N and classification
best = []
for i, d, a in halves:
    b = a.get('best')
    if b:
        best.append((b['N'], i, d, b, a))
best.sort(key=lambda t: t[0])


def where(b, a):
    tags = []
    if min(abs(b['g']), abs(b['s'])) < 0.05:
        tags.append('g s ~ 0 (min(|g|,|s|) = %.1e)' % min(abs(b['g']), abs(b['s'])))
    if abs(b['h']) < 0.05:
        tags.append('h ~ 0 (%.1e)' % b['h'])
    sc = b['g'] ** 2 + 4 * abs(b['g']) * (abs(b['h']) + abs(b['s']))
    if abs(b['dell']) < 0.05 * sc:
        tags.append('D_ell boundary (rel %.1e)' % (abs(b['dell']) / sc))
    vn = math.hypot(*b['v'])
    if vn < 0.05 * (1 + abs(b['g'] * b['s'])):
        tags.append('v ~ 0 (|v| = %.1e)' % vn)
    if abs(b['th']) < 0.05:
        tags.append('h-turning point (tangent h-component %.1e)' % b['th'])
    if b['maxabs'] > 1e6:
        tags.append('|X| large (%.1e)' % b['maxabs'])
    L = a.get('last') or {}
    if L and L.get('step') == b.get('step'):
        tags.append('at the arc end (%s)' % a['end'])
    return tags or ['interior']


Nall = np.array([t[0] for t in best])
print('\nper half-arc minimum of N: log10 min %.2f, 5%% %.2f, median %.2f, max %.2f' % (
    np.log10(Nall.min()), np.percentile(np.log10(Nall), 5), np.median(np.log10(Nall)), np.log10(Nall.max())))
print('where the half-arc minimum sits: %s' % dict(Counter(where(b, a)[0].split(' (')[0] for _, _, _, b, a in best)))
print('the 12 smallest half-arc minima:')
for N, i, d, b, a in best[:12]:
    print('  start %6d %-5s log10 N %.2f at (h, g, s) = (%.4f, %.4f, %.4f), rows %s; %s' % (
        i, d, math.log10(N), b['h'], b['g'], b['s'], ' '.join('%.1f' % math.log10(abs(x)) for x in b['rho']), '; '.join(where(b, a))))
# interior minima: exclude g s ~ 0, h ~ 0, |X| large, arc ends
inter = [(N, i, d, b, a) for N, i, d, b, a in best if where(b, a) == ['interior']]
if inter:
    print('interior half-arc minima (none of the tags): %d; log10 min %.2f, median %.2f' % (
        len(inter), math.log10(inter[0][0]), np.median([math.log10(t[0]) for t in inter])))
    for N, i, d, b, a in inter[:6]:
        print('  start %6d %-5s log10 N %.2f at (h, g, s) = (%.4f, %.4f, %.4f), rows %s, v %s, th %.2f' % (
            i, d, math.log10(N), b['h'], b['g'], b['s'], ' '.join('%.1f' % math.log10(abs(x)) for x in b['rho']),
            np.round(b['v'], 3), b['th']))
# sign changes
sc = [(c, i, d) for i, d, a in halves for c in a.get('signch', [])]
print('\nrow sign changes along the half-arcs: %d; per row %s' % (len(sc), dict(Counter(names[c['row']] for c, _, _ in sc))))
if sc:
    No = np.array([c['Nother'] for c, _, _ in sc])
    print('at a sign change, max of the other four |rho| (min over the two bracketing points): log10 min %.2f, median %.2f' % (
        np.log10(No.min()), np.median(np.log10(No))))
    for c, i, d in sorted(sc, key=lambda t: t[0]['Nother'])[:8]:
        print('  start %6d %-5s %s changes sign near (h, g, s) = (%.4f, %.4f, %.4f): other rows log10 %.2f; rows before %s after %s' % (
            i, d, names[c['row']], c['h'], c['g'], c['s'], math.log10(c['Nother']),
            ' '.join('%.1f' % math.log10(abs(x)) for x in c['rho_prev']), ' '.join('%.1f' % math.log10(abs(x)) for x in c['rho'])))
    print('half-arcs with at least one sign change: %d of %d; two rows changing sign within one step: %d' % (
        len(set((i, d) for _, i, d in sc)), len(halves),
        sum(1 for (i, d) in set((i, d) for _, i, d in sc) if len(set(c['step'] for c, i2, d2 in sc if (i2, d2) == (i, d))) < len([1 for c, i2, d2 in sc if (i2, d2) == (i, d)]))))
# turning points, crossings
tp = sum(len(a.get('turns', [])) for _, _, a in halves)
print('\nh-turning points passed: %d (on %d half-arcs)' % (tp, sum(1 for _, _, a in halves if a.get('turns'))))
cr = [(c, i) for i, d, a in halves for c in a.get('cross', [])]
known = [c for c, i in cr if c['dist'] < 1e-6]
new = [c for c, i in cr if c['dist'] >= 1e-6 and c['res'] < 1e-13]
print('crossings of h = 1: %d; at a known certified real point %d (other than the start: %d); at real points not in '
      'M79\'s union (polished residual < 1e-13) %d (in D_ell: %d)' % (len(cr), len(known),
      sum(1 for c, i in cr if c['dist'] < 1e-6 and c['index'] != i), len(new), sum(1 for c in new if c['dell'] > 0)))
# components (arcs) by the "passes through" relation
par = {}
def find(x):
    while par.get(x, x) != x:
        x = par[x]
    return x
for r in R:
    par.setdefault(r['index'], r['index'])
    if 'covered_by' in r:
        par[find(r['index'])] = find(r['covered_by'])
for i, d, a in halves:
    for c in a.get('cross', []):
        if c['dist'] < 1e-6:
            par.setdefault(c['index'], c['index'])
            par[find(c['index'])] = find(i)
comps = Counter(find(r['index']) for r in R)
print('start points grouped by arcs through them: %d groups; sizes %s' % (len(comps), sorted(comps.values(), reverse=True)[:15]))
