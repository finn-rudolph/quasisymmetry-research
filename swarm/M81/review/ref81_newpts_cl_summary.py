"""Cluster-result check of M81/ARCS: summary of ref81_newpts_cl.py's runs (writes swarm/M81/review/ref81_newpts_cl.txt).
usage: ref81_newpts_cl_summary.py RUNDIR   (RUNDIR holds newpts_cl.jsonl, newpts_cl_oldtan.jsonl, newpts_cl_alt.jsonl,
newpts_cl_hp.jsonl, arcpts_cl.jsonl, arcpts_cl_hp.jsonl, arcpts_cl_oldtan.jsonl, refine_cl.jsonl (the lane's refine.py at
refine_cl_args.txt; summary refine_cl.txt); the args files are in swarm/M81/review/)
Per crossing of newpts_cl_args.txt the first record that certifies the cluster's crossing (cl_dist < 1e-6, E_T PASS,
excluded with five rows) among: the main run (400 bits), the 1000-bit rerun, the old-tangent re-track, the same point
reached on another half-arc (alt).  Distinctness from 40-digit certified midpoints (mpmath) against each other, from
float64 values against the 1127 (starts.json) and the 110 (the referee's certified midpoints)."""
import sys, os, json, math
from collections import Counter
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
M81 = os.path.dirname(HERE)
mp.mp.dps = 50


def load(fn):
    p = os.path.join(sys.argv[1], fn)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def good(o):
    return bool(o and o.get('et_pass') and (o.get('cl_dist') if o.get('cl_dist') is not None else 1) < 1e-6
                and o.get('excluded') and o.get('ncert') == 5 and not o.get('error'))


def tag(a):
    return 'n%d%s%d' % (int(a[0]), a[1][0], int(a[2]))


A = [l.split() for l in open(os.path.join(HERE, 'newpts_cl_args.txt')) if l.strip()]
main = {o['tag']: o for o in load('newpts_cl.jsonl')}
hp = {o['tag']: o for o in load('newpts_cl_hp.jsonl')}
old = {o['tag']: o for o in load('newpts_cl_oldtan.jsonl')}
alt = load('newpts_cl_alt.jsonl')
starts = json.load(open(os.path.join(M81, 'starts.json')))
SG = np.array([[float(r['X'][9]), float(r['X'][10])] for r in starts])
N110 = {}
for f in ('newpts.jsonl', 'newpts_redo.jsonl'):
    for l in open(os.path.join(HERE, 'runs', f)):
        o = json.loads(l)
        if o.get('et_pass') and o.get('h') == 1.0:
            N110[o['tag']] = (float(o['g']), float(o['s']))
G110 = np.array(list(N110.values()))


def sdist(P, q):
    return np.max(np.abs(P - np.asarray(q)[None, :]) / np.maximum(np.abs(P), 1.0), axis=1)


out = []
L = ['# ref81_newpts_cl.py (the referee\'s ref81_newpts.work, unchanged: E_T certificate at h = 1 in the M79 referee\'s',
     '# engine, 400 bits, box 2^-120, det C_{J,I}; CORE10 candidates by M81\'s elimination continued in arb, keepers of',
     '# (nr2, ni2) counted; parametric Krawczyk on M65\'s FastPoly; five rows on X x P) at the 230 crossings of h = 1 that',
     '# the cluster arcs (M81/ARCS) found beyond the 1237 (newpts_cl_args.txt); arc re-tracked with M81_STOPDELL=0.',
     '# cl_dist: scaled distance of the certified (g, s) to the cluster\'s float64 crossing; route: main (400 bits),',
     '# hp (1000 bits, box 2^-300), oldtan (re-tracked with the tangent rule of checkout 12a32a9), alt (the same',
     '# crossing reached on another half-arc of the cluster file).',
     '# tag         route    h  g              s              D_ell det K   ov  signs  elim(cand,lims,keep)  log10 |row|/f_abs  cl_dist']
for a in A:
    t = tag(a)
    tg = (float(a[4]), float(a[5]))
    cands = [('main', main.get(t)), ('hp', hp.get(t)), ('oldtan', old.get(t))]
    for o in alt:
        if o.get('cl_dist') is not None and max(abs(o['g'] - tg[0]) / max(abs(tg[0]), 1), abs(o['s'] - tg[1]) / max(abs(tg[1]), 1)) < 1e-6:
            cands.append(('alt:' + o['tag'], o))
    pick = next(((r, o) for r, o in cands if good(o)), None)
    if pick is None:
        r, o = 'none', main.get(t) or {}
    else:
        r, o = pick
    out.append((a, t, r, o, pick is not None))
    e = o.get('elim') or {}
    L.append('%-13s %-7s %s %+.10f %+.10f %s %s %s %s %s %s %s %.1e' % (
        t, r[:7], '1', o.get('g', float('nan')), o.get('s', float('nan')), o.get('dell'), o.get('detCJI_excl0'),
        o.get('c10_krawczyk'), o.get('overlap'), o.get('signs'), (e.get('ncand'), e.get('nlims'), e.get('nkeep')),
        ' '.join('%.1f' % x[2] for x in o.get('rows', [])), o.get('cl_dist') if o.get('cl_dist') is not None else float('nan')))
cert = [(a, t, r, o) for a, t, r, o, ok in out if ok]
nonc = [(a, t, r, o) for a, t, r, o, ok in out if not ok]
L.append('')
L.append('crossings: %d; the cluster\'s crossing certified (E_T PASS, cl_dist < 1e-6) and excluded by stage 10 with all five '
         'rows certified: %d (routes %s); not certified: %d' % (len(out), len(cert), dict(Counter(r.split(':')[0] for _, _, r, _ in cert)), len(nonc)))
for a, t, r, o in nonc:
    L.append('   not certified: %s (cluster g, s = %s, %s; start D_ell %s): the re-tracked arc does not reach it (closest '
             'collected point %.1e away; certified there instead: a point at cl_dist %.1e)' % (
                 t, a[4], a[5], next(s_['dell'] for s_ in starts if s_['index'] == int(a[0])), o.get('track_dist', float('nan')),
                 o.get('cl_dist') if o.get('cl_dist') is not None else float('nan')))
# distinctness
P40 = [(t, mp.mpf(o['g40']), mp.mpf(o['s40'])) for a, t, r, o in cert]
md = mp.inf; mpair = None
for i in range(len(P40)):
    for j in range(i):
        d = max(abs(P40[i][1] - P40[j][1]) / max(abs(P40[j][1]), 1), abs(P40[i][2] - P40[j][2]) / max(abs(P40[j][2]), 1))
        if d < md:
            md, mpair = d, (P40[i][0], P40[j][0])
GS = np.array([[o['g'], o['s']] for a, t, r, o in cert])
d1127 = np.array([sdist(SG, q).min() for q in GS])
d110 = np.array([sdist(G110, q).min() for q in GS])
nd = sum(1 for a, t, r, o in cert if o.get('dell') == '+')
L.append('distinct: certified (g, s) pairwise scaled distance >= %s (%s, %s); to the 1127 >= %.2e; to the 110 >= %.2e; box '
         'radius 2^-120 (2^-300 for hp) relative: %d new distinct certified real points of E_T over h = 1, %d in D_ell '
         '(the certified D_ell sign of the box)' % (mp.nstr(md, 3), mpair[0], mpair[1], d1127.min(), d110.min(), len(cert), nd))
L.append('every certified point: det C_{J,I} != 0 on the box: %s; g, s bounded away from 0: %s; real midpoint: %s; exactly '
         'one keeper of (nr2, ni2) among the elimination candidates: %d of %d' % (
             all(o.get('detCJI_excl0') for _, _, _, o in cert), all(o.get('g_excl0') and o.get('s_excl0') for _, _, _, o in cert),
             all(o.get('mid_real') for _, _, _, o in cert), sum(1 for _, _, _, o in cert if (o.get('elim') or {}).get('nkeep') == 1), len(cert)))
sp = Counter(o['signs'] for _, _, _, o in cert)
spd = Counter(o['signs'] for _, _, _, o in cert if o.get('dell') == '+')
L.append('sign patterns (core[8], core[5], core[9], core[6], core[17]): %d distinct of 32 among the %d, %d among the %d in '
         'D_ell; per row, + count: %s' % (len(sp), len(cert), len(spd), nd, [sum(1 for _, _, _, o in cert if o['signs'][k] == '+') for k in range(5)]))
lr = np.array([max(x[2] for x in o['rows']) for _, _, _, o in cert])
L.append('certified N = max_i |row_i| / f_abs_i at the points: log10 min %.2f, median %.2f; in D_ell min %.2f' % (
    lr.min(), np.median(lr), min(max(x[2] for x in o['rows']) for _, _, _, o in cert if o.get('dell') == '+')))
L.append('precision: 400 bits except %s (1000 bits, box 2^-300)' % ', '.join(t for _, t, r, _ in cert if r == 'hp'))
# by-products: certified points of diverged re-tracks
by = []
for src, D in (('main', main), ('oldtan', old)):
    for t, o in D.items():
        if o.get('et_pass') and (o.get('cl_dist') or 0) >= 1e-6:
            q = (o['g'], o['s'])
            dn = min(sdist(GS, q).min(), sdist(SG, q).min(), sdist(G110, q).min())
            by.append((src, t, o, dn, sdist(SG, q).min(), sdist(G110, q).min()))
L.append('by-products (the re-tracked arc diverged from the cluster\'s and was polished on h = 1 elsewhere; certified there):')
for src, t, o, dn, ds, d1 in by:
    L.append('   %-7s %-13s g %+.10f s %+.10f D_ell %s signs %s: scaled distance to the 1127 %.1e, to the 110 %.1e, to the '
             'new certified %.1e' % (src, t, o['g'], o['s'], o.get('dell'), o.get('signs'), ds, d1, sdist(GS, (o['g'], o['s'])).min()))
# arc points
AP = [dict(o, route='main') for o in load('arcpts_cl.jsonl')] + [dict(o, route='hp') for o in load('arcpts_cl_hp.jsonl')] + \
    [dict(o, route='oldtan') for o in load('arcpts_cl_oldtan.jsonl')]
if AP:
    L.append('')
    L.append('# arc points (interior half-arc minima with log10 N <= -13.5 and the two smallest D_ell kept points away from g, '
             's, h ~ 0; arcpts_cl_args.txt): certified at refine.py\'s dyadic h*')
    args = {tag(a): a for a in (l.split() for l in open(os.path.join(HERE, 'arcpts_cl_args.txt')) if l.strip())}
    for o in sorted(AP, key=lambda o: list(args).index(o['tag']) if o['tag'] in args else 99):
        e = o.get('elim') or {}
        L.append('%-13s %-6s h* %.6f g %+.6f s %+.6f track %.1e cl %.1e E_T %s D_ell %s det %s K %s ov %s signs %s keep %s; '
                 'certified log10 |row|/f_abs %s (N %.2f)' % (
                     o['tag'], o['route'], o.get('h', float('nan')), o.get('g', float('nan')), o.get('s', float('nan')),
                     o.get('track_dist', float('nan')), o.get('cl_dist') if o.get('cl_dist') is not None else float('nan'),
                     o.get('et_pass'), o.get('dell'), o.get('detCJI_excl0'), o.get('c10_krawczyk'), o.get('overlap'),
                     o.get('signs'), e.get('nkeep'), ' '.join('%.2f' % x[2] for x in o.get('rows', [])),
                     max((x[2] for x in o.get('rows', [])), default=float('nan'))))
open(os.path.join(HERE, 'ref81_newpts_cl.txt'), 'w').write('\n'.join(L) + '\n')
# second engine: the lane's refine.py at the same crossings (refine_cl.jsonl; args refine_cl_args.txt)
RF = load('refine_cl.jsonl')
if RF:
    mine = {}
    for a, t, r, o in cert:
        mine[t] = o
        if r.startswith('alt:'):
            mine[r[4:]] = o
    K = ['# the lane\'s refine.py (M81_H1=1 M81_STOPDELL=0 M81_ROWEVERY=1000000; its own E_T driver of the M79 referee\'s',
         '# engine and c10.py\'s elimination, parametric Krawczyk and rows) at refine_cl_args.txt (226 of the 227: all but',
         '# 21507 plus 10205, which only the old tangent rule reaches), compared with ref81_newpts_cl.txt',
         '# tag          E_T  D_ell K    overlap rows signs (mine)  match nr2, ni2 (log10)  |dg|, |ds| to mine']
    nag = nfive = npass = 0
    for o in RF:
        t = 'n%d%s%d' % (o['index'], o['direction'][0], o['step'])
        m = mine.get(t, {})
        ag = o.get('signs') == m.get('signs')
        nag += ag; nfive += o.get('certified_rows') == 5; npass += bool(o.get('et_pass'))
        lm = lambda v: math.log10(v) if v and v > 0 else float('nan')
        dd = max(abs(o['g'] - m.get('g', float('nan'))), abs(o['s'] - m.get('s', float('nan'))))
        K.append('%-13s %-4s %s %-4s %-7s %d %s (%s) %s %.0f %.0f  %.1e' % (
            t, o.get('et_pass'), o.get('dell'), o.get('c10_krawczyk'), o.get('match_overlap'), o.get('certified_rows', 0),
            o.get('signs'), m.get('signs'), 'agree' if ag else 'DIFFER', lm(o.get('match_nr2')), lm(o.get('match_ni2')), dd))
    K.append('')
    K.append('refine.py records: %d; E_T PASS %d; all five rows certified %d; signs equal to ref81_newpts_cl at %d' % (
        len(RF), npass, nfive, nag))
    got = {'n%d%s%d' % (o['index'], o['direction'][0], o['step']) for o in RF}
    for a in (l.split() for l in open(os.path.join(HERE, 'refine_cl_args.txt')) if l.strip()):
        if tag(a) not in got:
            K.append('no record: %s (refine.py stopped: its E_T driver gave a NaN box, at 400 bits and again at 1000 bits, '
                     'box 2^-300; ref81_newpts certifies this point at 400 bits)' % tag(a))
    open(os.path.join(HERE, 'refine_cl.txt'), 'w').write('\n'.join(K) + '\n')
    print(K[-1])
print('\n'.join(L[-30:]))
