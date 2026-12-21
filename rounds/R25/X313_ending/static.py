"""Static import arithmetic for the X313 ending plan (rounds/R25/X313_ending/plan.md).

Run from the repository root:
    SW_CORES=4-7 SW_MEM_GB=3 swarm/sw run ORCH rounds/R25/X313_ending/static.py > rounds/R25/X313_ending/static.txt

Reads the Lean import headers of lean-pressure/QS, the per-module seconds and peaks of swarm/M273/modules.tsv
(measured where complete, else the larger of elapsed-at-failure and the historical record, as in M273 and X313's
price.py) and Lake's per-module seconds of X315's cached build (swarm/X315/build.txt). Nothing is built or timed.
Seconds are single-module figures from different protocols; sums and chains are heuristic, not a build time.
"""
import csv, functools, os, re, sys
from collections import defaultdict

sys.setrecursionlimit(100000)
ROOT = 'lean-pressure'
mods = {}
for d, _, fs in os.walk(os.path.join(ROOT, 'QS')):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(d, f)
            m = os.path.relpath(p, ROOT)[:-5].replace(os.sep, '.')
            with open(p, encoding='utf-8') as fh:
                mods[m] = {mm.group(1) for line in fh
                           if (mm := re.match(r'^(?:(?:public|meta|private) )*import (QS\.[.\w]+)', line))}
rev = defaultdict(set)
for m, ims in mods.items():
    for i in ims:
        rev[i].add(m)

# X313's eleven deleted import edges (swarm/X313/price.py, skip()).
def skip(n, m):
    if n == 'QS.Proofs.QuarticRigidity':
        return m.endswith('QuarticRigidityMoving')
    if n == 'QS.Proofs.ClockCurveExclusionFilters':
        return 'ClockHarmonic' in m or 'ClockDiskInputFive' in m
    if n == 'QS.Lib.ClockEndBalanceBounded':
        return 'ClockBounded' in m or 'ClockDiskInputFive' in m
    return False

def fl(x):
    try:
        return float(x)
    except ValueError:
        return 0.0

m273, peak, home = {}, {}, {}
with open('swarm/M273/modules.tsv') as f:
    rows = csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t')
    for r in rows:
        t = fl(r['elapsed_s'])
        m273[r['module']] = t if r['meas_status'] == 'ok' else max(t, fl(r['rec_max_s']))
        peak[r['module']] = max(fl(r['peak_rss_gb']), fl(r['rec_peak_gib']))
        home[r['module']] = r['home']

x315, edited = {}, set()
with open('swarm/X315/build.txt') as f:
    for line in f:
        mm = re.match(r'^\w+ ([\d.]+) (edited|other) (QS\.\S+)', line)
        if mm:
            x315[mm.group(3)] = float(mm.group(1))
            if mm.group(2) == 'edited':
                edited.add(mm.group(3))

def users(start):
    seen, todo = set(), [start]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo += rev.get(x, ())
    return seen

affected = set().union(*(users(e) for e in edited))
UNMEASURED = 20.0  # modules newer than M273 (none heavy)

def w(m, mode):
    c = m273.get(m, UNMEASURED)
    if mode == 'x315' and m in affected:
        c = x315.get(m, min(c, 60.0))  # X315 lists every edited module and every build of 60 s or more
    return c

def closure(seeds, cut):
    seen, todo = set(), list(seeds)
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        seen.add(x)
        todo += [y for y in mods.get(x, ()) if not (cut and skip(x, y))]
    return seen

def chain(top, mode, cut):
    @functools.lru_cache(None)
    def L(m):
        best, arg = 0.0, None
        for y in mods.get(m, ()):
            if cut and skip(m, y):
                continue
            v = L(y)[0]
            if v > best:
                best, arg = v, y
        return best + w(m, mode), arg
    total, path, x = L(top)[0], [], top
    while x:
        path.append(x)
        x = L(x)[1]
    return total, [(p.split('.')[-1], round(w(p, mode))) for p in path if w(p, mode) >= 300], L

T44 = 'QS.Proofs.PressureRigidity'
TRIG = 'QS.Proofs.Rigidity'
print('X315: %d edited modules, %d modules downstream of them (Lake seconds used there)' % (len(edited), len(affected)))
print()
print('1. The cut (X313 price.py, 11 import edges in 3 files), on this tree')
for seeds in ([T44], [T44, TRIG]):
    a, b = closure(seeds, False), closure(seeds, True)
    rem = a - b
    by = defaultdict(int)
    for m in rem:
        by[home.get(m, '?').split()[0]] += 1
    print('  closure of %s: %d -> %d modules, %d removed, by home %s, unmeasured removed %d'
          % ('+'.join(s.split('.')[-1] for s in seeds), len(a), len(b), len(rem), dict(by),
             sum(m not in m273 for m in rem)))
    print('    removed module seconds: M273 with records %.1f' % sum(m273[m] for m in rem if m in m273))
print()
print('2. Module seconds in the closure of 44 (sum over modules, not a wall time)')
for mode in ('m273', 'x315'):
    a, b = closure([T44], False), closure([T44], True)
    print('  %-5s now %9.0f   after cut %9.0f' % (mode, sum(w(m, mode) for m in a), sum(w(m, mode) for m in b)))
print('  whole package (all of QS/, x315): %.0f' % sum(w(m, 'x315') for m in mods))
print()
print('3. Longest import chain (sum of single-module seconds along it; steps of 300 s or more shown)')
for top in (T44, TRIG):
    for mode in ('m273', 'x315'):
        for cut in (False, True):
            t, steps, _ = chain(top, mode, cut)
            print('  %-10s %-4s %-9s %7.0f s = %4.1f h  %s' % (top.split('.')[-1], mode,
                  'after cut' if cut else 'now', t, t / 3600, steps))
deleted = closure([T44], False) - closure([T44], True)
for cut in (False, True):
    _, _, L = chain(T44, 'x315', cut)
    ends = sorted(((L(m)[0], m) for m in mods if not (cut and m in deleted)), reverse=True)
    print('  whole package, x315, %s: longest chains end at'
          % ('after the cut, with the 101 modules deleted' if cut else 'now'))
    shown = set()
    for t, m in ends:
        path, x = [], m
        while x:
            path.append(x)
            x = L(x)[1]
        key = tuple(p for p in path if w(p, 'x315') >= 300)
        if key in shown:
            continue
        shown.add(key)
        print('    %7.0f s = %4.1f h  %s via %s' % (t, t / 3600, m.split('.')[-1],
              [(p.split('.')[-1], round(w(p, 'x315'))) for p in key]))
        if len(shown) == 4:
            break
print()
print('4. Highest single-module peaks (GB measured or GiB recorded, M273) in the closure of 44')
for cut in (False, True):
    c = closure([T44], cut)
    top = sorted(((peak.get(m, 0.0), m.split('.')[-1]) for m in c), reverse=True)[:8]
    print('  %-9s %s' % ('after cut' if cut else 'now', [(round(p), n) for p, n in top]))
print()
print('5. Rebuild after an edit to one 25 file (its users in the closure of 44 after the cut)')
kept = closure([T44], True)
for f in ['QS.Lib.ClockCurveExclusionCurve', 'QS.Lib.ClockCurveExclusionModes', 'QS.Lib.ClockCurveExclusionCases',
          'QS.Lib.ClockCurveExclusionProfiles', 'QS.Lib.ClockCurveExclusionConic',
          'QS.Lib.ClockCurveExclusionFourth', 'QS.Lib.ActiveClockFieldTerminal',
          'QS.Lib.ClockEndBalanceStationaryEnd', 'QS.Lib.ClockEndBalanceBounded', 'QS.Lib.ClockEndBalanceFullEnd',
          'QS.Lib.ClockCurveExclusionUnit', 'QS.Lib.ClockCurveExclusionFrameStep',
          'QS.Lib.ClockDiskInputIncrements', 'QS.Proofs.ClockCurveExclusionLocal',
          'QS.Proofs.ClockCurveExclusionSpin', 'QS.Proofs.ClockCurveExclusionFilters',
          'QS.Proofs.CubicFirstExclusionTaylor', 'QS.Proofs.QuarticRigidityConstant']:
    u = users(f) & kept
    heavy = sorted(((round(w(m, 'x315')), m.split('.')[-1], round(peak.get(m, 0))) for m in u
                    if w(m, 'x315') >= 300), reverse=True)
    print('  %-34s %4d modules %7.0f s  heavy (s, module, GB): %s'
          % (f.split('.')[-1], len(u), sum(w(m, 'x315') for m in u), heavy[:4]))
print()
print('PASS. Static import arithmetic only.')
