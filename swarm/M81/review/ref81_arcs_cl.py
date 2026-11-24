"""Cluster-result check of M81/ARCS (job 30244094): integrity and summary of arcs.py's output, streamed (the cluster
file is 785 MB with lines up to 32 MB; summarize_arcs.py loads everything and does not fit in 3 GB).

Same definitions as swarm/M81/summarize_arcs.py (half-arc minima and their tags, net sign changes, crossings, groups,
fits along the kept points); checked by running this script on the lane's local file scratch/arcs_dell.jsonl and
comparing with swarm/M81/arcs_summary.txt.  Additions: integrity (start set, duplicates, parse errors, covered_by
consistency), time per step along the file (code version across the preemption restarts), the D_ell boundary crossings
(STOPDELL = 0), the parts of arcs in D_ell, and the crossings of h = 1 compared with the 1127 starts AND the 110 new
points of M81 (certified g, s of the referee's review/runs/newpts*.jsonl).

usage: ref81_arcs_cl.py ARCS.jsonl [--args NEWARGS.txt]   (summary to stdout; NEWARGS: the new crossings, one line
  'start direction step 1.0 g s' per distinct new point, for ref81_newpts.py)
"""
import sys, os, json, math
import numpy as np
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
M81 = os.path.dirname(HERE)
names = ['core[8]', 'core[5]', 'core[9]', 'core[6]', 'core[17]']


def net_changes(a):
    """summarize_arcs.net_changes"""
    out = []
    by = {}
    for c in a.get('signch', []):
        by.setdefault(c['row'], []).append(c)
    for row, L in by.items():
        L.sort(key=lambda c: c['step'])
        cl = [[L[0]]]
        for c in L[1:]:
            if c['step'] - cl[-1][-1]['step'] <= 40:
                cl[-1].append(c)
            else:
                cl.append([c])
        for C in cl:
            if len(C) % 2 == 1:
                m = C[len(C) // 2]
                m = dict(m); m['nflips'] = len(C)
                m['Nother'] = min(c['Nother'] for c in C)
                out.append(m)
    return out


def net_turns(a):
    T = a.get('turns', [])
    if not T:
        return []
    cl = [[T[0]]]
    for t in T[1:]:
        if abs(t['h'] - cl[-1][-1]['h']) <= 1e-5 * max(1.0, abs(t['h'])):
            cl[-1].append(t)
        else:
            cl.append([t])
    return [C[0] for C in cl if len(C) % 2 == 1]


def where(b, a):
    """summarize_arcs.where (a: the compact half-arc)"""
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
    if a.get('last_step') is not None and a.get('last_step') == b.get('step'):
        tags.append('at the arc end (%s)' % a['end'])
    return tags or ['interior']


def compact(a):
    """the half-arc without its per-step lists: what the summary needs"""
    c = dict(end=a.get('end', 'missing'), steps=a.get('steps', 0), nelim=a.get('nelim', 0), nfail=a.get('nfail', 0),
             hrange=a.get('hrange'), best=a.get('best'), rowmin=a.get('rowmin'), cross=a.get('cross', []),
             dcross=a.get('dcross', []), nraw=len(a.get('signch', [])), netch=net_changes(a), nturns=net_turns(a),
             last_step=(a.get('last') or {}).get('step'), arcl=a.get('arcl'))
    hs = [k['h'] for k in a.get('keep', []) if 'h' in k and 'stop' not in k]
    dh = np.diff(hs)
    dh = dh[np.abs(dh) > 1e-6]
    c['kturns'] = int(np.sum(np.sign(dh[1:]) != np.sign(dh[:-1]))) if len(dh) > 1 else 0
    kp = [k for k in a.get('keep', []) if 'rho' in k]
    c['kp'] = np.array([[k['g'], k['s'], k['h'], k['N'], k['dell']] + list(k['rho']) for k in kp]).reshape(-1, 10)
    c['kp_step'] = np.array([k['step'] for k in kp], dtype=int)
    # the stop record (the last kept entry with 'stop'), for D_ell
    st = [k for k in a.get('keep', []) if 'stop' in k]
    c['stop'] = st[-1] if st else None
    # steps with 'core' failures among kept points
    c['kfail'] = Counter(k.get('core') for k in a.get('keep', []) if 'core' in k)
    return c


def main():
    path = sys.argv[1]
    argsout = sys.argv[sys.argv.index('--args') + 1] if '--args' in sys.argv else None
    starts = json.load(open(os.path.join(M81, 'starts.json')))
    sidx = {r['index']: r['dell'] for r in starts}
    SG = np.array([[float(r['X'][9]), float(r['X'][10])] for r in starts])
    SI = np.array([r['index'] for r in starts])
    # the 110 new points of M81 (the referee's certified midpoints)
    NP110 = []
    for f in ('newpts.jsonl', 'newpts_redo.jsonl'):
        for l in open(os.path.join(HERE, 'runs', f)):
            o = json.loads(l)
            if o.get('et_pass') and o.get('h') == 1.0:
                NP110.append((o['tag'], float(o['g']), float(o['s'])))
    d110 = {}
    for t, g, s in NP110:
        d110[t] = (g, s)
    NP110 = np.array(list(d110.values()))

    # ---- pass: stream ----
    R = []          # (index, dell0, covered_by or None, {dir: compact}, time, fileline)
    bad = 0; nline = 0; seen = Counter(); keys = Counter()
    with open(path) as fh:
        for ln, line in enumerate(fh):
            nline += 1
            if not line.endswith('\n'):
                print('WARNING: line %d has no newline (truncated?)' % (ln + 1))
            try:
                r = json.loads(line)
            except Exception as ex:
                bad += 1
                print('PARSE ERROR line %d: %r (%d bytes)' % (ln + 1, ex, len(line)))
                continue
            seen[r['index']] += 1
            keys[tuple(sorted(r.keys()))] += 1
            if 'covered_by' in r:
                R.append((r['index'], r['dell0'], r['covered_by'], None, None, ln))
            else:
                R.append((r['index'], r['dell0'], None, {d: compact(r[d]) for d in ('plus', 'minus') if d in r},
                          r.get('time'), ln))
            del r
    print('# %s: %d lines, %d parse errors; %d distinct start indices; duplicates %d; key sets %s' % (
        path, nline, bad, len(seen), sum(1 for v in seen.values() if v > 1), dict(keys)))
    missing = set(sidx) - set(seen); extra = set(seen) - set(sidx)
    which = 'all' if len(seen) > 500 else 'dell'
    exp = set(i for i, d in sidx.items() if which == 'all' or d == '+')
    print('start set: starts.json has %d (%d in D_ell); this file: %d of the %s class present, missing %d, extra %d' % (
        len(sidx), sum(1 for d in sidx.values() if d == '+'), len(set(seen) & exp), which, len(exp - set(seen)),
        len(set(seen) - exp)))
    print('dell0 field agrees with starts.json: %s' % all(sidx.get(i) == d for i, d, *_ in R))
    T = [t for t in R if t[2] is None]
    cov = [t for t in R if t[2] is not None]
    print('tracked %d, skipped as covered %d' % (len(T), len(cov)))
    # covered_by consistency: the covering arc's crossings include the covered index at dist < 1e-6 and it was
    # written earlier in the file
    pos = {t[0]: t[5] for t in R}
    hits = defaultdict(set)
    for i, d0, cb, H, tm, ln in T:
        for dn, a in H.items():
            for c in a['cross']:
                if c['dist'] < 1e-6:
                    hits[c['index']].add(i)
    okc = sum(1 for i, d0, cb, H, tm, ln in cov if i in hits and cb in hits[i] and pos.get(cb, 1e9) < ln)
    print('covered_by consistent (the covering arc, earlier in the file, crosses h = 1 at that point within 1e-6): %d of %d'
          % (okc, len(cov)))
    halves = [(i, d, H[d]) for i, d0, cb, H, tm, ln in T for d in ('plus', 'minus') if d in H]
    nmiss = sum(1 for i, d0, cb, H, tm, ln in T for d in ('plus', 'minus') if d not in H)
    errs = [(i, d, a['end']) for i, d, a in halves if a['end'].startswith('error')]
    print('half-arcs: %d (missing direction: %d); errors: %d' % (len(halves), nmiss, len(errs)))
    for e in errs[:5]:
        print('   ', e[0], e[1], e[2][:300].replace('\n', ' | '))
    # time per step along the file (code version across the restarts)
    tps = [(ln, tm / max(1, H['plus']['steps'] + H['minus']['steps'])) for i, d0, cb, H, tm, ln in T
           if tm and 'plus' in H and 'minus' in H and H['plus']['steps'] + H['minus']['steps'] >= 200]
    if tps:
        tps.sort()
        L = np.array(tps)
        nb = 8
        print('time per step (s, wall time of the start point / its steps; start points with >= 200 steps) by file position:')
        for k in range(nb):
            sel = L[(L[:, 0] >= k * nline / nb) & (L[:, 0] < (k + 1) * nline / nb)]
            if len(sel):
                print('   lines %4d-%4d: n %3d, median %.4f, 10%% %.4f, 90%% %.4f' % (
                    k * nline // nb + 1, (k + 1) * nline // nb, len(sel), np.median(sel[:, 1]),
                    np.percentile(sel[:, 1], 10), np.percentile(sel[:, 1], 90)))

    # ---- the lane's summary (summarize_arcs.py) ----
    print('\n## summarize_arcs.py statistics (same definitions)')
    print('half-arcs: %d; end reasons %s' % (len(halves), dict(Counter(a['end'].split(' ')[0] for _, _, a in halves))))
    st = [a['steps'] for _, _, a in halves]
    print('steps per half-arc: median %d, max %d, total %d; core10 restarts by elimination %d, core10 failures %d' % (
        np.median(st), max(st), sum(st), sum(a['nelim'] for _, _, a in halves), sum(a['nfail'] for _, _, a in halves)))
    hl = [a['hrange'][0] for _, _, a in halves if a['hrange']]; hu = [a['hrange'][1] for _, _, a in halves if a['hrange']]
    print('h range covered: min %.4f, max %.4f' % (min(hl), max(hu)))
    best = sorted([(a['best']['N'], i, d, a['best'], a) for i, d, a in halves if a['best']], key=lambda t: t[0])
    Nall = np.array([t[0] for t in best])
    print('\nper half-arc minimum of N: log10 min %.2f, 5%% %.2f, median %.2f, max %.2f' % (
        np.log10(Nall.min()), np.percentile(np.log10(Nall), 5), np.median(np.log10(Nall)), np.log10(Nall.max())))
    print('where the half-arc minimum sits: %s' % dict(Counter(where(b, a)[0].split(' (')[0] for _, _, _, b, a in best)))
    print('the 12 smallest half-arc minima:')
    for N, i, d, b, a in best[:12]:
        print('  start %6d %-5s log10 N %.2f at (h, g, s) = (%.4f, %.4f, %.4f), rows %s; %s' % (
            i, d, math.log10(N), b['h'], b['g'], b['s'], ' '.join('%.1f' % math.log10(max(abs(x), 1e-300)) for x in b['rho']),
            '; '.join(where(b, a))))
    inter = [(N, i, d, b, a) for N, i, d, b, a in best if where(b, a) == ['interior']]
    if inter:
        print('interior half-arc minima (none of the tags): %d; log10 min %.2f, median %.2f' % (
            len(inter), math.log10(inter[0][0]), np.median([math.log10(t[0]) for t in inter])))
        for N, i, d, b, a in inter[:8]:
            print('  start %6d %-5s log10 N %.2f at (h, g, s) = (%.4f, %.4f, %.4f), rows %s, v %s, th %.2f, D_ell %s' % (
                i, d, math.log10(N), b['h'], b['g'], b['s'], ' '.join('%.1f' % math.log10(max(abs(x), 1e-300)) for x in b['rho']),
                np.round(b['v'], 3), b['th'], '+' if b['dell'] > 0 else '-'))
    sc = [(c, i, d) for i, d, a in halves for c in a['netch']]
    raw = sum(a['nraw'] for _, _, a in halves)
    print('\nrow sign changes along the half-arcs: %d raw flips, %d net sign changes after merging flips within 40 steps; '
          'per row %s' % (raw, len(sc), dict(Counter(names[c['row']] for c, _, _ in sc))))
    if sc:
        No = np.array([c['Nother'] for c, _, _ in sc])
        print('at a net sign change, max of the other four |rho| (min over the flips of the cluster): log10 min %.2f, '
              '5%% %.2f, median %.2f' % (np.log10(No.min()), np.percentile(np.log10(No), 5), np.median(np.log10(No))))
        for c, i, d in sorted(sc, key=lambda t: t[0]['Nother'])[:8]:
            print('  start %6d %-5s %s changes sign near (h, g, s) = (%.4f, %.4f, %.4f) [%d flips]: other rows log10 %.2f; '
                  'rows %s' % (i, d, names[c['row']], c['h'], c['g'], c['s'], c['nflips'], math.log10(c['Nother']),
                               ' '.join('%.1f' % math.log10(max(abs(x), 1e-300)) for x in c['rho'])))
        print('half-arcs with at least one net sign change: %d of %d' % (len(set((i, d) for _, i, d in sc)), len(halves)))
        res = [(c, i, d) for c, i, d in sc if c['Nother'] >= 1e-14]
        away = [(c, i, d) for c, i, d in res if min(abs(c['g']), abs(c['s'])) > 0.05 and abs(c['h']) > 0.05]
        print('net sign changes with the other four rows resolved (Nother >= 1e-14, above the float64 floor): %d; of these '
              'away from g, s, h ~ 0 (all > 0.05): %d; per row %s' % (len(res), len(away), dict(Counter(names[c['row']] for c, _, _ in away))))
        if away:
            Na = np.array([c['Nother'] for c, _, _ in away])
            print('  there, Nother: log10 min %.2f, 5%% %.2f, median %.2f; in D_ell: %d; the smallest:' % (
                np.log10(Na.min()), np.percentile(np.log10(Na), 5), np.median(np.log10(Na)), sum(1 for c, _, _ in away if c['dell'] > 0)))
            for c, i, d in sorted(away, key=lambda t: t[0]['Nother'])[:8]:
                print('   start %6d %-5s %s at (h, g, s) = (%.4f, %.4f, %.4f): other rows log10 %.2f; rows %s; D_ell %s' % (
                    i, d, names[c['row']], c['h'], c['g'], c['s'], math.log10(c['Nother']),
                    ' '.join('%.1f' % math.log10(max(abs(x), 1e-300)) for x in c['rho']), '+' if c['dell'] > 0 else '-'))
    tp = [(t, i, d) for i, d, a in halves for t in a['nturns']]
    print('\nh-turning points passed (after merging sign flips of the tangent\'s h-component at one h): %d on %d half-arcs' % (
        len(tp), len(set((i, d) for _, i, d in tp))))
    cr = [(c, i, d) for i, d, a in halves for c in a['cross']]
    known = [c for c, i, d in cr if c['dist'] < 1e-6]
    new = [(c, i, d) for c, i, d in cr if c['dist'] >= 1e-6 and c['res'] < 1e-13]
    print('crossings of h = 1: %d; at a known certified real point %d (other than the start: %d); at real points not in '
          'M79\'s union (polished residual < 1e-13) %d (in D_ell: %d); not polished (residual >= 1e-13): %d' % (
              len(cr), len(known), sum(1 for c, i, d in cr if c['dist'] < 1e-6 and c['index'] != i), len(new),
              sum(1 for c, _, _ in new if c['dell'] > 0), sum(1 for c, _, _ in cr if c['dist'] >= 1e-6 and not c['res'] < 1e-13)))
    par = {}

    def find(x):
        while par.get(x, x) != x:
            x = par[x]
        return x
    for i, d0, cb, H, tm, ln in R:
        par.setdefault(i, i)
        if cb is not None:
            par[find(i)] = find(cb)
    for i, d, a in halves:
        for c in a['cross']:
            if c['dist'] < 1e-6:
                par.setdefault(c['index'], c['index'])
                par[find(c['index'])] = find(i)
    comps = Counter(find(t[0]) for t in R)
    keep_ = []
    if new:
        NPn = np.array([[c['g'], c['s']] for c, _, _ in new])
        for k in range(len(NPn)):
            if all(np.max(np.abs(NPn[k] - NPn[j]) / np.maximum(np.abs(NPn[j]), 1.0)) > 1e-6 for j in keep_):
                keep_.append(k)
        print('distinct new real points over h = 1 (crossings not in M79\'s union, deduplicated at 1e-6): %d (in D_ell %d)' % (
            len(keep_), sum(1 for k in keep_ if new[k][0]['dell'] > 0)))
    print('start points grouped by arcs through them: %d groups; sizes %s' % (len(comps), sorted(comps.values(), reverse=True)[:15]))
    print('h-turning points read from the kept points (every 25th step): %d on %d of %d half-arcs' % (
        sum(a['kturns'] for _, _, a in halves), sum(1 for _, _, a in halves if a['kturns'] > 0), len(halves)))
    KP = [(a['kp'], i, d) for i, d, a in halves if len(a['kp'])]
    P = np.vstack([k for k, _, _ in KP])
    lab = [(i, d) for k, i, d in KP for _ in range(len(k))]
    kpos = np.concatenate([np.arange(len(k)) for k, _, _ in KP])
    halfmap = {(i, d): a for i, d, a in halves}
    lg = np.log10(np.abs(P[:, 0])); lN = np.log10(P[:, 3])
    A = np.column_stack([np.ones(len(P)), lg, np.log10(np.abs(P[:, 1])), np.log10(np.abs(P[:, 2]))])
    cf, *_ = np.linalg.lstsq(A, lN, rcond=None)
    z = lN - A @ cf
    print('\nalong the arcs (%d kept points with rows): log10 N = %.2f + %.2f log10|g| + %.2f log10|s| + %.2f log10|h| '
          '(residual std %.2f)' % (len(P), cf[0], cf[1], cf[2], cf[3], np.std(z)))
    aw = (np.abs(P[:, 1]) > 0.05) & (np.abs(P[:, 2]) > 0.05)
    A2 = np.column_stack([np.ones(aw.sum()), lg[aw]])
    c2, *_ = np.linalg.lstsq(A2, lN[aw], rcond=None)
    z2 = lN[aw] - A2 @ c2
    print('kept points with |s|, |h| > 0.05 (%d): log10 N = %.2f + %.2f log10|g| (residual std %.2f); furthest below:' % (
        aw.sum(), c2[0], c2[1], np.std(z2)))
    idx2 = np.where(aw)[0]
    for k in np.argsort(z2)[:6]:
        p = P[idx2[k]]; i, d = lab[idx2[k]]
        print('     start %6d %-5s (h, g, s) = (%.4f, %.4f, %.4f): log10 N %.2f, %.2f below; rows %s; D_ell %s' % (
            i, d, p[2], p[0], p[1], math.log10(p[3]), -z2[k], ' '.join('%.1f' % math.log10(max(abs(x), 1e-300)) for x in p[5:]),
            '+' if p[4] > 0 else '-'))
    for lo, hi in ((0, 0.01), (0.01, 0.1), (0.1, 1), (1, 3), (3, 10), (10, 1e9)):
        m = (np.abs(P[:, 0]) >= lo) & (np.abs(P[:, 0]) < hi)
        if m.sum():
            print('   |g| in [%g, %g): %5d kept points, log10 N median %.2f, min %.2f' % (lo, hi, m.sum(), np.median(lN[m]), lN[m].min()))

    # ---- additions ----
    print('\n## additions (cluster run, no stop at the D_ell boundary)')
    # D_ell: boundary crossings, arcs from outside that enter D_ell, kept points in D_ell
    nd = sum(len(a['dcross']) for _, _, a in halves)
    ent = [(i, d, a) for i, d, a in halves if sidx[i] == '-' and any(c['into'] == '+' for c in a['dcross'])]
    lea = [(i, d, a) for i, d, a in halves if sidx[i] == '+' and any(c['into'] == '-' for c in a['dcross'])]
    print('D_ell boundary crossings recorded: %d on %d half-arcs; half-arcs from a start outside D_ell that enter D_ell: %d '
          '(of %d); from a start in D_ell that leave it: %d (of %d)' % (
              nd, sum(1 for _, _, a in halves if a['dcross']), len(ent), sum(1 for i, _, _ in halves if sidx[i] == '-'),
              len(lea), sum(1 for i, _, _ in halves if sidx[i] == '+')))
    ind = P[:, 4] > 0
    print('kept points with rows in D_ell: %d of %d; there log10 N: min %.2f, 1%% %.2f, median %.2f' % (
        ind.sum(), len(P), lN[ind].min(), np.percentile(lN[ind], 1), np.median(lN[ind])))
    # kept points in D_ell on half-arcs whose start is outside D_ell (new pieces of E_T(R) cap D_ell)
    outs = np.array([sidx[i] == '-' for i, d in lab])
    m = ind & outs
    print('kept points in D_ell on half-arcs from starts outside D_ell (pieces of E_T(R) in D_ell the local run did not '
          'see): %d; log10 N min %.2f, median %.2f' % (m.sum(), lN[m].min() if m.sum() else float('nan'),
                                                          np.median(lN[m]) if m.sum() else float('nan')))
    # interior-type minimum restricted to D_ell and away from g, s, h ~ 0: the kept points
    away = ind & (np.abs(P[:, 0]) > 0.05) & (np.abs(P[:, 1]) > 0.05) & (np.abs(P[:, 2]) > 0.05)
    print('kept points in D_ell with |g|, |s|, |h| > 0.05: %d; log10 N min %.2f, 0.1%% %.2f, median %.2f; the smallest:' % (
        away.sum(), lN[away].min(), np.percentile(lN[away], 0.1), np.median(lN[away])))
    ia = np.where(away)[0]
    for k in ia[np.argsort(lN[away])[:6]]:
        p = P[k]; i, d = lab[k]
        print('     start %6d %-5s (h, g, s) = (%.4f, %.4f, %.4f): log10 N %.2f; rows %s' % (
            i, d, p[2], p[0], p[1], lN[k], ' '.join('%.1f' % math.log10(max(abs(x), 1e-300)) for x in p[5:])))
    # half-arc minima in D_ell, interior
    inD = [(N, i, d, b, a) for N, i, d, b, a in inter if b['dell'] > 0]
    print('interior half-arc minima in D_ell: %d; log10 min %.2f' % (len(inD), math.log10(inD[0][0]) if inD else float('nan')))
    if '--arcpts' in sys.argv:
        # arc points to certify (ref81_newpts at refine.py's dyadic h*): the interior half-arc minima with
        # log10 N <= -13.5 and the two smallest kept points in D_ell with |g|, |s|, |h| > 0.05 (on different half-arcs)
        fn = sys.argv[sys.argv.index('--arcpts') + 1]
        sel = [(i, d, b['step'], b['h'], b['g'], b['s'], b['N']) for N, i, d, b, a in inter if N <= 10 ** -13.5]
        used = set()
        for k in ia[np.argsort(lN[away])]:
            i, d = lab[k]
            if (i, d) in used:
                continue
            used.add((i, d))
            p = P[k]
            sel.append((i, d, int(halfmap[(i, d)]['kp_step'][kpos[k]]), p[2], p[0], p[1], p[3]))
            if len(used) == 2:
                break
        with open(fn, 'w') as fo:
            for i, d, stp, h, g, s, N in sel:
                fo.write('%d %s %d %r %r %r\n' % (i, d, stp, float(h), float(g), float(s)))
        print('arc points to certify (interior minima with log10 N <= -13.5, two smallest D_ell kept points away from '
              'g, s, h ~ 0): %d written to %s' % (len(sel), fn))
        for t in sel:
            print('   %6d %-5s step %5d (h, g, s) = (%.4f, %.4f, %.4f) log10 N %.2f' % (t[0], t[1], t[2], t[3], t[4], t[5], math.log10(t[6])))
    # crossings: new against the 1127 and the 110
    print('\ncrossings of h = 1 not in M79\'s union, compared with M81\'s 110 new points (referee\'s certified g, s):')
    D = []
    for k in keep_:
        c, i, d = new[k]
        dd = np.max(np.abs(NP110 - np.array([c['g'], c['s']])[None, :]) / np.maximum(np.abs(NP110), 1.0), axis=1).min()
        ds = np.max(np.abs(SG - np.array([c['g'], c['s']])[None, :]) / np.maximum(np.abs(SG), 1.0), axis=1).min()
        D.append((k, dd, ds))
    old = [t for t in D if t[1] < 1e-6]
    fresh = [t for t in D if t[1] >= 1e-6]
    print('  distinct crossings not in the union: %d; at one of the 110 (scaled distance < 1e-6): %d; beyond the 1237: %d '
          '(in D_ell %d)' % (len(D), len(old), len(fresh), sum(1 for k, _, _ in fresh if new[k][0]['dell'] > 0)))
    hit110 = set()
    for k, dd, ds in old:
        c = new[k][0]
        j = int(np.argmin(np.max(np.abs(NP110 - np.array([c['g'], c['s']])[None, :]) / np.maximum(np.abs(NP110), 1.0), axis=1)))
        hit110.add(j)
    print('  of the 110, reached by the cluster arcs: %d' % len(hit110))
    if fresh:
        mind = np.array([min(t[1], t[2]) for t in fresh])
        print('  the new ones: scaled distance to the 1237: min %.2e, median %.2e; |g| min %.2e, |s| min %.2e; residual '
              'max %.1e' % (mind.min(), np.median(mind), min(abs(new[k][0]['g']) for k, _, _ in fresh),
                            min(abs(new[k][0]['s']) for k, _, _ in fresh), max(new[k][0]['res'] for k, _, _ in fresh)))
        steps_ = np.array([new[k][0]['step'] for k, _, _ in fresh])
        print('  step of the crossing on its half-arc: median %d, max %d; > 2000 (beyond the local run): %d' % (
            np.median(steps_), steps_.max(), (steps_ > 2000).sum()))
        fr_from = Counter(sidx[new[k][1]] for k, _, _ in fresh)
        print('  from starts in D_ell / outside: %s' % dict(fr_from))
        # pairwise distance among the fresh ones
        F = np.array([[new[k][0]['g'], new[k][0]['s']] for k, _, _ in fresh])
        if len(F) > 1:
            pd = min(np.max(np.abs(F[a_] - F[b_]) / np.maximum(np.abs(F[b_]), 1.0)) for a_ in range(len(F)) for b_ in range(a_))
            print('  smallest scaled distance between two of them: %.2e' % pd)
        if argsout:
            with open(argsout, 'w') as fo:
                for k, _, _ in fresh:
                    c, i, d = new[k]
                    fo.write('%d %s %d 1.0 %r %r\n' % (i, d, c['step'], c['g'], c['s']))
            print('  written: %s (%d lines)' % (argsout, len(fresh)))


if __name__ == '__main__':
    main()
