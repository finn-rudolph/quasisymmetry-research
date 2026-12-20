"""Analysis of the uniform measurement M273/main (job 33713390) in scratch/M273/main/ (extracted by ORCH).

Prints, for cost_map.md:
 1. status counts, nodes and CPU types, restarts;
 2. totals: elapsed, CPU, import-only elapsed, own elapsed (elapsed minus the import-only run of the same header);
 3. calibration: the 16 modules run again two at a time with and without --profile (calib_prof, calib_plain), against
    their main run (eight at a time): profile overhead and contention factors;
 4. faithfulness of the invocation against the Lake records (modules with both): ratio measured / recorded;
 5. per node: own-time ratio to the records and import-only times, to compare the three nodes;
 6. profile coverage: share of (elapsed - import) that the cumulative profile categories account for, and the
    kernel ('type checking') share;
 7. the slowest modules by own time, the largest peaks, and modules slow in main but absent from the records;
 8. the three OOM kills: what else ran at the time (from running_at_start and the memory log).
Usage: python swarm/M273/analyze_main.py [DIR]   (default scratch/M273/main)
"""
import collections, csv, glob, json, os, statistics, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'scratch', 'M273', 'main')


def load(sub):
    out = {}
    for p in glob.glob(os.path.join(D, sub, '*.json')):
        r = json.load(open(p))
        out[r['module']] = r
    return out


M, CP, CN = load('modules'), load('calib_prof'), load('calib_plain')
tab = {r['module']: r for r in csv.DictReader((l for l in open(os.path.join(ROOT, 'swarm', 'M273', 'modules.tsv'))
                                               if not l.startswith('#')), delimiter='\t')}


import re
# measure.py's PROF_RE takes [\d.]+ and so drops Lean's e-notation (times >= 1000 s print as `1.14e+03s`).
# Recover such entries from the output tail kept in the record (the last 600 characters of an ok run).
E_RE = re.compile(r'^\t(.+?) ([\d.]+e[+-]?\d+)(m?s)$')


def prof(r):
    mm = r.get('main') or {}
    p = dict(mm.get('profile') or {})
    for ln in (mm.get('output_tail') or '').splitlines():
        e = E_RE.match(ln)
        if e and e.group(1) not in p:
            p[e.group(1)] = float(e.group(2)) / (1000 if e.group(3) == 'ms' else 1)
    return p


def wall(r):
    return (r.get('main') or {}).get('wall') or 0.0


def cpu(r):
    m = r.get('main') or {}
    return (m.get('user') or 0.0) + (m.get('sys') or 0.0)


def imp(r):
    return (r.get('header') or {}).get('wall') or 0.0


def own(r):
    return max(wall(r) - imp(r), 0.0)


def q(xs, f):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(f * len(xs)))] if xs else float('nan')


print('== 1. status, nodes')
print('modules', len(M), collections.Counter(r['status'] for r in M.values()))
print('by host and CPU:', collections.Counter((r.get('host'), r.get('cpu_model')) for r in M.values()))
print('by restart:', collections.Counter(r.get('restart') for r in M.values()))
print('threads:', collections.Counter(r.get('threads') for r in M.values()))

ok = {m: r for m, r in M.items() if r['status'] == 'ok'}
print('\n== 2. totals over %d ok modules' % len(ok))
W, C, I, O = (sum(f(r) for r in ok.values()) for f in (wall, cpu, imp, own))
print('elapsed %.0f s (%.1f h), CPU %.0f s (%.1f h), import-only %.0f s (%.1f h), own %.0f s (%.1f h)' %
      (W, W / 3600, C, C / 3600, I, I / 3600, O, O / 3600))
print('import-only per module: median %.1f s, 90%% %.1f s, max %.1f s' %
      (q([imp(r) for r in ok.values()], .5), q([imp(r) for r in ok.values()], .9), max(imp(r) for r in ok.values())))
small = [r for r in ok.values() if own(r) < 60]
print('modules with own < 60 s: %d, their elapsed %.0f s, of which import %.0f s' %
      (len(small), sum(wall(r) for r in small), sum(imp(r) for r in small)))
hdr_cpu = sum(((r.get('header') or {}).get('user') or 0) + ((r.get('header') or {}).get('sys') or 0) for r in ok.values())
print('import-only CPU %.0f s vs import-only elapsed %.0f s (the rest is waiting on storage)' % (hdr_cpu, I))

print('\n== 3. calibration (16 modules; main ran 8 workers x 4 threads, calib 2 workers x 4 threads)')
print('%-50s %8s %8s %8s %6s %6s' % ('module', 'main', 'prof', 'plain', 'p/pl', 'm/p'))
rp, rm, rc = [], [], []
for m in sorted(CP):
    a, b, c = M.get(m), CP.get(m), CN.get(m)
    if not (a and b and c) or a['status'] != 'ok':
        continue
    pp = wall(b) / max(wall(c), 1e-9)
    mp = wall(a) / max(wall(b), 1e-9)
    rp.append(pp)
    rm.append(mp)
    rc.append(cpu(a) / max(cpu(b), 1e-9))
    print('%-50s %8.1f %8.1f %8.1f %6.2f %6.2f  CPU main %.1f prof %.1f plain %.1f  main host %s' % (
        m, wall(a), wall(b), wall(c), pp, mp, cpu(a), cpu(b), cpu(c), a.get('host')))
print('profile overhead prof/plain: median %.3f (min %.3f, max %.3f)' % (statistics.median(rp), min(rp), max(rp)))
print('main/calib elapsed: median %.3f (min %.3f, max %.3f); CPU ratio median %.3f' %
      (statistics.median(rm), min(rm), max(rm), statistics.median(rc)))
print('calib own-time ratio main/prof (elapsed - import):',
      ' '.join('%.2f' % (own(M[m]) / max(own(CP[m]), 1e-9)) for m in sorted(CP) if m in M and own(CP[m]) > 5))

print('\n== 4. faithfulness: measured elapsed / largest recorded Lake time (modules with a record >= 60 s)')
rat = []
for m, r in ok.items():
    t = tab.get(m)
    if t and t['rec_max_s'] and float(t['rec_max_s']) >= 60:
        rat.append((wall(r) / float(t['rec_max_s']), own(r) / float(t['rec_max_s']), m, wall(r),
                    float(t['rec_max_s']), float(t['rec_min_s']), r.get('host')))
rat.sort()
print('n %d; elapsed ratio median %.2f, quartiles %.2f %.2f; own ratio median %.2f' %
      (len(rat), statistics.median(x[0] for x in rat), q([x[0] for x in rat], .25), q([x[0] for x in rat], .75),
       statistics.median(x[1] for x in rat)))
print('lowest and highest ratios (measured, record max, record min, host):')
for x in rat[:6] + rat[-8:]:
    print('  %5.2f  %-50s %8.0f %8.0f %8.0f %s' % (x[0], x[2], x[3], x[4], x[5], x[6]))

print('\n== 5. per node')
for h in sorted({r.get('host') for r in ok.values()}):
    rs = [x for x in rat if x[6] == h]
    hs = [r for r in ok.values() if r.get('host') == h]
    print('%s: %d ok modules; elapsed/record median %s (n %d); import-only median %.1f s; own total %.0f s' % (
        h, len(hs), ('%.2f' % statistics.median(x[0] for x in rs)) if rs else '-', len(rs),
        q([imp(r) for r in hs], .5), sum(own(r) for r in hs)))

print('\n== 6. profile coverage of (elapsed - import) for ok modules with own >= 300 s')
cov = []
for m, r in ok.items():
    if own(r) < 300:
        continue
    pr = prof(r)
    s = sum(v for k, v in pr.items() if k != 'import')
    k = pr.get('type checking', 0.0)
    e = pr.get('elaboration', 0.0)
    cov.append((s / own(r), k / own(r), e / own(r), m, own(r), cpu(r) / max(wall(r), 1e-9)))
cov.sort()
print('n %d; covered share median %.2f, quartiles %.2f %.2f; kernel share median %.2f' % (
    len(cov), statistics.median(x[0] for x in cov), q([x[0] for x in cov], .25), q([x[0] for x in cov], .75),
    statistics.median(x[1] for x in cov)))
print('lowest coverage (covered, kernel, elaboration shares; own s; CPU/elapsed):')
for x in cov[:12]:
    print('  %4.2f %4.2f %4.2f  %-48s %7.0f  %.2f' % (x[0], x[1], x[2], x[3], x[4], x[5]))
print('highest coverage:')
for x in cov[-6:]:
    print('  %4.2f %4.2f %4.2f  %-48s %7.0f  %.2f' % (x[0], x[1], x[2], x[3], x[4], x[5]))
par = [x[5] for x in cov]
print('CPU/elapsed for these modules: median %.2f, max %.2f (4 threads allowed)' % (statistics.median(par), max(par)))
# where the own time of all ok modules with own >= 60 s goes: kernel ('type checking'), main-thread categories
# (elaboration of definitions and statements, compilation, serialization, ...), and the unattributed rest
# (presumably proof bodies elaborated asynchronously, whose tactic time the cumulative profile does not collect)
cls = collections.defaultdict(lambda: [0, 0.0, 0.0, 0.0, 0.0])
for m, r in ok.items():
    o = own(r)
    if o < 60:
        continue
    pr = prof(r)
    k = min(pr.get('type checking', 0.0), o)
    other = min(sum(v for kk, v in pr.items() if kk not in ('import', 'type checking')), o - k)
    c = 'kernel >= 80 %' if k >= 0.8 * o else ('unattributed >= 50 %' if o - k - other >= 0.5 * o else 'mixed')
    cls[c][0] += 1
    cls[c][1] += o
    cls[c][2] += k
    cls[c][3] += other
    cls[c][4] += o - k - other
print('own time of ok modules with own >= 60 s by class (n, own, kernel, other profiled, unattributed):')
for c, (n, o, k, oth, u) in sorted(cls.items(), key=lambda kv: -kv[1][1]):
    print('  %-22s n %4d  own %7.0f  kernel %7.0f  other %7.0f  unattributed %7.0f' % (c, n, o, k, oth, u))
print('largest unattributed modules (own, kernel, other, unattributed; family):')
un = []
for m, r in ok.items():
    o = own(r)
    pr = prof(r)
    k = min(pr.get('type checking', 0.0), o)
    other = min(sum(v for kk, v in pr.items() if kk not in ('import', 'type checking')), o - k)
    un.append((o - k - other, o, k, other, m))
for u, o, k, oth, m in sorted(un, reverse=True)[:15]:
    print('  %7.0f %7.0f %7.0f %7.0f  %-48s %s' % (o, k, oth, u, m, tab.get(m, {}).get('family', '')))

print('\n== 7. slowest by own time (all statuses; elapsed, own, CPU, peak GB, kernel s, record max, status)')
allr = sorted(M.values(), key=lambda r: -own(r))
for r in allr[:30]:
    t = tab.get(r['module'], {})
    pr = prof(r)
    print('  %8.0f %8.0f %8.0f %7.1f %7s %8s  %-8s %s' % (
        wall(r), own(r), cpu(r), ((r.get('main') or {}).get('maxrss_kb') or 0) / 2 ** 20,
        ('%.0f' % pr['type checking']) if 'type checking' in pr else '-', t.get('rec_max_s') or '-', r['status'],
        r['module']))
print('largest peaks (GB):')
for r in sorted(M.values(), key=lambda r: -((r.get('main') or {}).get('maxrss_kb') or 0))[:15]:
    print('  %7.1f  %-8s %s' % (((r.get('main') or {}).get('maxrss_kb') or 0) / 2 ** 20, r['status'], r['module']))
print('slow in main (own >= 600 s) without any record:')
for r in allr:
    t = tab.get(r['module'], {})
    if own(r) >= 600 and not t.get('rec_max_s'):
        print('  %8.0f s own, %6.1f GB  %s  [%s]' % (own(r), ((r.get('main') or {}).get('maxrss_kb') or 0) / 2 ** 20,
                                                   r['module'], t.get('family') or t.get('home')))

print('\n== 9. modules with own >= 300 s whose profile covers < 5 %: profile size, CPU, sys, output end')
for x in cov:
    if x[0] >= 0.05:
        continue
    r = M[x[3]]
    mm = r['main']
    print('  %-46s host %s restart %s wall %.0f cpu %.0f sys %.0f profile keys %d; tail %r' % (
        x[3], r.get('host'), r.get('restart'), mm['wall'], cpu(r), mm.get('sys') or 0, len(mm.get('profile') or {}),
        (mm.get('output_tail') or '')[-160:]))

print('\n== 10. own time from the main process\'s own import entry (profile "import"), where profiled')
d1 = [(own(r), wall(r) - ((r['main'].get('profile') or {}).get('import') or imp(r)), r['module'])
      for r in ok.values() if (r['main'].get('profile') or {}).get('import') is not None]
print('profiled ok modules %d; sum own (header-based) %.0f s, sum own (own import entry) %.0f s' % (
    len(d1), sum(a for a, b, m in d1), sum(b for a, b, m in d1)))
print('main-process import entry: median %.1f s; header import-only wall median %.1f s' % (
    q([(r['main'].get('profile') or {}).get('import') for r in ok.values()
       if (r['main'].get('profile') or {}).get('import') is not None], .5), q([imp(r) for r in ok.values()], .5)))

print('\n== 11. faithfulness against the fastest and the slowest record (records >= 60 s)')
band = collections.Counter()
for x in rat:
    lo, hi = x[5], x[4]
    w = x[3]
    if 0.67 * lo <= w <= 1.5 * hi:
        band['within [0.67 min, 1.5 max]'] += 1
    elif w < 0.67 * lo:
        band['below 0.67 x fastest record'] += 1
    else:
        band['above 1.5 x slowest record'] += 1
print(dict(band))
for x in rat:
    if x[3] < 0.67 * x[5] or x[3] > 1.5 * x[4]:
        print('  %-50s measured %7.0f record min %7.0f max %7.0f host %s' % (x[2], x[3], x[5], x[4], x[6]))

print('\n== 12. profile entries recovered from e-notation, and the largest categories, for selected modules')
for m in ['QS.Data.TransverseInvRawTangent', 'QS.Data.TransverseInvMid', 'QS.Data.TransverseInvCorrections',
          'QS.Data.QuarticRigidityFullFifth', 'QS.Data.QuarticRigidityHalfSplitWind', 'QS.Lib.ClockBoundedCheck',
          'QS.Data.TransverseEndSliceFour', 'QS.Data.RankMixedQuartic', 'QS.Data.TransverseInvScaledJets']:
    r = M.get(m)
    if not r:
        continue
    base = (r.get('main') or {}).get('profile') or {}
    full = prof(r)
    rec = {k: v for k, v in full.items() if k not in base}
    top = sorted(full.items(), key=lambda kv: -kv[1])[:7]
    print('  %s own %.0f CPU %.0f; recovered %s; top %s' % (m, own(r), cpu(r),
          {k: round(v) for k, v in rec.items()}, [(k, round(v, 1)) for k, v in top]))

print('\n== 13. own time by dominant profile category (ok modules, own >= 60 s; "blocked (unaccounted)" and import'
      ' excluded: waiting time that overlaps the rest)')
SKIP = ('import', 'blocked (unaccounted)')


def split(r):
    """own time split into kernel, typeclass inference, interpretation, other profiled, unattributed (capped)."""
    o = own(r)
    pr = prof(r)
    parts = {}
    left = o
    for k in ('type checking', 'typeclass inference', 'interpretation'):
        v = min(pr.get(k, 0.0), left)
        parts[k] = v
        left -= v
    v = min(sum(x for kk, x in pr.items() if kk not in SKIP + ('type checking', 'typeclass inference',
                                                                'interpretation')), left)
    parts['other'] = v
    parts['unattributed'] = left - v
    return o, parts


dom = collections.defaultdict(lambda: [0, 0.0])
fam = collections.defaultdict(lambda: collections.Counter())
for m, r in ok.items():
    o, parts = split(r)
    if o < 60:
        continue
    d = max(parts, key=parts.get)
    dom[d][0] += 1
    dom[d][1] += o
    f = tab.get(m, {}).get('family') or '(no family)'
    for k, v in parts.items():
        fam[f][k] += v
    fam[f]['own'] += o
for d, (n, o) in sorted(dom.items(), key=lambda kv: -kv[1][1]):
    print('  dominant %-20s n %4d own %8.0f s' % (d, n, o))
print('by family (own s; shares kernel / typeclass / interpretation / other / unattributed):')
for f, c in sorted(fam.items(), key=lambda kv: -kv[1]['own']):
    o = c['own']
    print('  %8.0f  %4.2f %4.2f %4.2f %4.2f %4.2f  %s' % (o, c['type checking'] / o, c['typeclass inference'] / o,
                                                       c['interpretation'] / o, c['other'] / o, c['unattributed'] / o,
                                                       f))
tot = collections.Counter()
for m, r in ok.items():
    o, parts = split(r)
    for k, v in parts.items():
        tot[k] += v
    tot['own'] += o
print('all ok modules: own %.0f s; kernel %.0f, typeclass %.0f, interpretation %.0f, other %.0f, unattributed %.0f' % (
    tot['own'], tot['type checking'], tot['typeclass inference'], tot['interpretation'], tot['other'],
    tot['unattributed']))

print('\n== 8. timeouts and OOM kills')
for r in M.values():
    if r['status'] != 'ok':
        mm = r.get('main') or {}
        print('  %-8s %-45s elapsed %7.0f peak %6.1f GB host %s running_at_start %s started %s finished %s' % (
            r['status'], r['module'], mm.get('wall') or 0, (mm.get('maxrss_kb') or 0) / 2 ** 20, r.get('host'),
            r.get('running_at_start'), r.get('started'), r.get('finished')))
