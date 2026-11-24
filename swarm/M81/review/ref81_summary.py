"""Referee of M81: summaries of the referee's runs (the .txt logs cited in REVIEW.md).
usage: ref81_summary.py SCRATCHDIR   (reads check_s8123.jsonl, fibre2.jsonl, all.jsonl, all_redo.jsonl, newpts.jsonl,
newpts_redo.jsonl, refine.jsonl, audit2.jsonl there; writes swarm/M81/review/ref81_{sample,all,newpts,audit}.txt)"""
import sys, os, json, math
import numpy as np
from collections import Counter
D = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))


def load(fn):
    p = os.path.join(D, fn)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def out(fn, lines):
    open(os.path.join(HERE, fn), 'w').write('\n'.join(lines) + '\n')


# ---------------- sample: M65's construction
C = {o['tag']: o for o in load('check_s8123.jsonl')}
Fb = {}
for o in load('fibre_s8123.jsonl'):          # first pass (ref81_fibre.py: float64, else arb track_ball on every path)
    if o.get('nmatch') == 1 and o.get('nearest_to_m81_is_match'):
        Fb[o['tag']] = dict(o, nlims=o['nreal'] - o['nfail'], lost_near=[v for v in o.get('fail_start_dists', []) if v <= 10],
                            far=sum(1 for v in o.get('fail_start_dists', []) if v > 10), nearest_is_match=True, pass_=1)
for o in load('fibre2.jsonl'):               # second pass (ref81_fibre2.py) where the first did not settle it
    if o['tag'] not in Fb:
        Fb[o['tag']] = dict(o, pass_=2)
ALL = {o['index']: o for o in load('all.jsonl')}
ALL.update({o['index']: o for o in load('all_redo.jsonl')})
AUD = {o['index']: o for o in load('audit2.jsonl')}
jobs = json.load(open(os.path.join(HERE, 'jobs_s8123.json')))
L = ['# M65\'s construction at the sample of ref81_jobs.py, seed 8123 (22 random D_ell, 8 random outside, edge cases 53478,',
     '# 52979): ref81_check.py (E_T certificate; msolve real fibre at a nearby rational point) and ref81_fibre2.py (every',
     '# real fibre point continued to the target: float64 with an arb polish, else arb on a fixed grid when the start is',
     '# within 10 of (q/2, -r/2) in (nr2, ni2); "far": float64 failed and the start is further; where ref81_fibre.py, the',
     '# first pass (arb track_ball on every path float64 lost), already found one match equal to M81\'s point, its numbers',
     '# are shown, marked p1; "lost" lists the (nr2, ni2) distances of the starts of lost paths within 10).  Columns: point, D_ell',
     '# sign, msolve real points, real limits / distinct, paths lost near / far, real limits matching (q/2, -r/2) to',
     '# 1e-10, the next one\'s scaled distance in (nr2, ni2), the limit nearest M81\'s x25 (distance; is it the match);',
     '# CORE10 point certified (my Krawczyk; rho* = from ref81_all.py, my rerun from M81\'s point, where ref81_check.py\'s',
     '# float64 continuation found no match), overlap, signs mine / M81, rows certified; elimination audit in arb',
     '# (distinct keepers / M81\'s point is the keeper).']
n = dict(total=0, done=0, unique=0, m81match=0, excl=0, agree=0, five=0, aud=0)
nexts = []
for j in jobs:
    t = j['tag']; c = C.get(t); f = Fb.get(t)
    if c is None:
        L.append('%-8s msolve not run (time)' % t); continue
    n['total'] += 1
    if not c.get('c10_krawczyk') and j['index'] in ALL:
        a = ALL[j['index']]
        c = dict(c, c10_krawczyk=a.get('c10_krawczyk'), c10_rho=str(a.get('c10_rho')) + '*', overlap=a.get('overlap'),
                 signs=a.get('signs'), ncert=a.get('ncert'), excluded=a.get('excluded'),
                 signs_agree=a.get('signs') == (j.get('m81') or {}).get('signs'))
    au = AUD.get(j['index'], {})
    n['aud'] += au.get('nkeep') == 1 and bool(au.get('m81_is_keeper'))
    if c.get('excluded'):
        n['excl'] += 1
    if c.get('signs_agree'):
        n['agree'] += 1
    if c.get('ncert') == 5:
        n['five'] += 1
    if f is None:
        L.append('%-8s %s nreal %3s  fibre not run  K %s(%s) ov %s %s/%s %s  audit %s/%s' % (
            t, c.get('dell'), (c.get('msolve') or {}).get('nreal'), c.get('c10_krawczyk'), c.get('c10_rho'), c.get('overlap'),
            c.get('signs'), (j.get('m81') or {}).get('signs'), c.get('ncert'), au.get('nkeep'), au.get('m81_is_keeper')))
        continue
    n['done'] += 1
    if f.get('nmatch') == 1:
        n['unique'] += 1
        if len(f['match_dists']) > 1:
            nexts.append(f['match_dists'][1])
    if f.get('nearest_is_match') and f.get('nearest_to_m81_x25', 1) < 1e-12:
        n['m81match'] += 1
    L.append('%-8s %s p%d nreal %3s  %3d/%3d  lost %s far %d  match %s next %.2e  nearest-to-M81 %.0e %s  K %s(%s) ov %s  %s/%s %s  audit %s/%s' % (
        t, c.get('dell'), f['pass_'], f.get('nreal'), f.get('nlims', -1), f.get('ndistinct', -1), ['%.2g' % v for v in f.get('lost_near', [])],
        f.get('far', -1), f.get('nmatch'), (f.get('match_dists') or [0, float('nan')])[1] if len(f.get('match_dists') or []) > 1 else float('nan'),
        f.get('nearest_to_m81_x25', float('nan')), 'match' if f.get('nearest_is_match') else 'OTHER',
        'PASS' if c.get('c10_krawczyk') else c.get('c10_krawczyk'), c.get('c10_rho'), c.get('overlap'), c.get('signs'),
        (j.get('m81') or {}).get('signs'), c.get('ncert'), au.get('nkeep'), au.get('m81_is_keeper')))
L.append('summary: msolve fibre at %(total)d points, continued at %(done)d: exactly one real match %(unique)d, the match is '
         'M81\'s point %(m81match)d; CORE10 point certified with five rows %(five)d, excluded %(excl)d, signs equal to M81\'s '
         '%(agree)d; audit: one keeper = M81\'s point %(aud)d' % n)
if nexts:
    L.append('next real fibre point in (nr2, ni2): scaled distance %.2e .. %.2e (median %.2e)' % (min(nexts), max(nexts), float(np.median(nexts))))
out('ref81_sample.txt', L)

# ---------------- all 1127
A = load('all.jsonl')
RD = {o['index']: o for o in load('all_redo.jsonl')}
A = [RD.get(o['index'], o) for o in A]
L = ['# ref81_all.py: all certified real points over h = 1 of M81 points.jsonl (+ points_hp.jsonl), my code from M81\'s x25:',
     '# E_T certificate (400 bits, 2^-120) with det C_{J,I}; Newton at 400 bits; my parametric Krawczyk; overlap; rows.',
     '# Redone (all_redo.jsonl): %s' % ', '.join('%d (%s)' % (i, o.get('prec', '?')) for i, o in sorted(RD.items()))]
c = Counter()
for o in A:
    c['n'] += 1
    for k in ('et_pass', 'detCJI_excl0', 'c10_krawczyk', 'overlap', 'excluded', 'agree'):
        c[k] += bool(o.get(k))
    c['five'] += o.get('ncert') == 5
    c['dell+'] += o.get('dell') == '+'
    if o.get('error') or not o.get('excluded') or not o.get('agree') or o.get('ncert') != 5:
        L.append('   %s' % {k: o.get(k) for k in ('index', 'et_pass', 'c10_krawczyk', 'c10_rho', 'overlap', 'signs', 'signs_m81', 'ncert', 'error')})
mt = [max(o['match']) for o in A if o.get('match')]
L.append('points %(n)d; E_T certified %(et_pass)d (D_ell + %(dell+)d); det C_{J,I} != 0 on the box %(detCJI_excl0)d; CORE10 Krawczyk PASS '
         '%(c10_krawczyk)d; (nr2, ni2) balls overlap (q/2, -r/2) %(overlap)d; excluded %(excluded)d; all five rows certified %(five)d; '
         'signs equal to M81\'s %(agree)d' % c)
if mt:
    L.append('match |nr2 - q/2| / |q/2|, |ni2 + r/2| / |r/2| at the Newton point: max %.1e' % max(mt))
L.append('X radius 2^-rho: %s' % dict(Counter(o.get('c10_rho') for o in A if o.get('c10_krawczyk'))))
out('ref81_all.txt', L)

# ---------------- new points and refined arc points
for fn, title, txt in (('newpts.jsonl', 'the 110 new real points over h = 1 (newpts_args.txt)', 'ref81_newpts.txt'),
                       ('refine.jsonl', 'four refined arc points (refine_args.txt), at refine.py\'s dyadic h*', 'ref81_refine.txt')):
    N = load(fn)
    if not N:
        continue
    if fn == 'newpts.jsonl':        # the redo (arb Newton for the candidates; 52174 minus 313 at 1000 bits, as M81)
        redo = {o['tag']: o for o in load('newpts_redo.jsonl')}
        N = [redo.get(o['tag'], o) for o in N]
    L = ['# ref81_newpts.py: %s; start re-tracked with M81\'s arcs.track, then my E_T certificate (Krawczyk on \'ET\', 400 bits,' % title,
         '# 2^-120; real; g s != 0; D_ell sign; det C_{J,I}), the elimination candidates (M81\'s c10.start) continued by my',
         '# Newton (float64, else arb), the distinct keepers of (nr2, ni2), my parametric Krawczyk and the rows.']
    M81 = {}
    if fn == 'newpts.jsonl':
        for l in open(os.path.join(ROOT, 'swarm', 'M81', 'scratch', 'newpts_merged.jsonl')):
            r = json.loads(l)
            M81[(r['index'], r['direction'][0], r['step'])] = r
    else:
        for l in open(os.path.join(ROOT, 'swarm', 'M81', 'scratch', 'refine.jsonl')):
            r = json.loads(l)
            M81[(r['index'], r['direction'][0], r['step'])] = r
    c = Counter()
    G = []
    GD = []
    for o in N:
        c['n'] += 1
        for k in ('et_pass', 'detCJI_excl0', 'c10_krawczyk', 'overlap', 'excluded'):
            c[k] += bool(o.get(k))
        c['dell+'] += o.get('dell') == '+'
        c['five'] += o.get('ncert') == 5
        c['unique'] += (o.get('elim') or {}).get('nkeep') == 1
        m = M81.get((o['index'], o['direction'][0], o['step']))
        ag = m is not None and m.get('signs') == o.get('signs')
        c['agree'] += ag
        if m is not None and o.get('g') is not None:
            GD.append(max(abs(m['g'] - o['g']) / max(abs(o['g']), 1), abs(m['s'] - o['s']) / max(abs(o['s']), 1)))
        if o.get('g') is not None:
            G.append((o['g'], o['s']))
        L.append('%-12s h %.13f g %+.10f s %+.10f %s det %s K %s ov %s %s (M81 %s) five %s elim %s %s' % (
            o['tag'], o.get('h', 1.0), o.get('g', float('nan')), o.get('s', float('nan')), o.get('dell'), o.get('detCJI_excl0'),
            o.get('c10_krawczyk'), o.get('overlap'), o.get('signs'), m.get('signs') if m else None, o.get('ncert') == 5,
            o.get('elim'), o.get('error') or ''))
    L.append('points %(n)d; E_T certified %(et_pass)d (D_ell + %(dell+)d); det C_{J,I} != 0 %(detCJI_excl0)d; one distinct '
             'keeper of (nr2, ni2) among the candidates %(unique)d; CORE10 Krawczyk %(c10_krawczyk)d; overlap %(overlap)d; '
             'excluded %(excluded)d; five rows %(five)d; signs equal to M81\'s %(agree)d' % c)
    if GD:
        L.append('my certified (g, s) against the (g, s) in M81\'s records (its float64 kernel-form polish, not the box): '
                 'max scaled difference %.1e' % max(GD))
    if fn == 'newpts.jsonl' and G:
        R = {}
        for f_ in ('points.jsonl', 'points_hp.jsonl'):
            for l in open(os.path.join(ROOT, 'swarm', 'M81', 'scratch', f_)):
                r = json.loads(l)
                R[r['index']] = r
        old = np.array([[float(r['g40']), float(r['s40'])] for r in R.values() if r.get('et_pass')])
        P = np.array(G)
        d_old = min(np.min(np.max(np.abs(old - p) / np.maximum(np.abs(old), 1), axis=1)) for p in P)
        d_new = min(np.max(np.abs(P[i] - P[j]) / np.maximum(np.abs(P[j]), 1)) for i in range(len(P)) for j in range(i))
        L.append('distinctness of my certified (g, s): to the 1127 min scaled distance %.2e; pairwise %.2e (box radii 2^-120 relative)'
                 % (d_old, d_new))
    out(txt, L)

# ---------------- audit
A = load('audit2.jsonl')
if A:
    c = Counter()
    L = ['# ref81_audit.py: the elimination candidates (residual < 1e-6) continued by Newton with all five unknowns free;',
         '# in arb at 256 bits; distinct fibre points that keep (nr2, ni2) to 1e-12, and whether M81\'s point is the keeper (1e-12).']
    for o in A:
        c['n'] += 1
        c['one'] += o.get('nkeep') == 1
        c['m81'] += bool(o.get('m81_is_keeper'))
        c['ball'] += (o.get('nball') or 0) > 0
        if o.get('nkeep') != 1 or not o.get('m81_is_keeper') or o.get('error'):
            L.append('   %s' % o)
    L.append('points %(n)d; exactly one distinct keeper %(one)d; M81\'s point is the keeper %(m81)d; float64 Newton needed before the arb polish at %(ball)d' % c)
    L.append('candidates with residual < 1e-6 per point: %s' % dict(sorted(Counter(o.get('nsmall') for o in A).items())))
    out('ref81_audit.txt', L)
print('written')
