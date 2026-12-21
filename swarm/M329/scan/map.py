#!/usr/bin/env python3
"""M329 NL2b static map: modules of 25's proof downstream of `Curve`, after X313's cut.

usage (repository root): swarm/sw run M329 swarm/M329/scan/map.py > swarm/M329/scan/map.txt

Static only (import headers, source text, recorded seconds). Reuses the cost model of
rounds/R25/X313_ending/static.py (M273 seconds with record fallback, X315 Lake seconds where affected).
For each module it prints: in the closure of 25's proof after the cut (the new route can use it), whether its
source names the type `Curve` (it states lemmas on a curve), its seconds and peak, and the rebuild scope of an
edit to it (users inside the closure of 44 after the cut). It also lists every line in such modules that names
level five or a bound of five, for the per-declaration map.
"""
import csv, os, re, sys
from collections import defaultdict

ROOT = 'lean-pressure'
src, mods = {}, {}
for d, _, fs in os.walk(os.path.join(ROOT, 'QS')):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(d, f)
            m = os.path.relpath(p, ROOT)[:-5].replace(os.sep, '.')
            with open(p, encoding='utf-8') as fh:
                src[m] = fh.read()
            mods[m] = {mm.group(1) for line in src[m].splitlines()
                       if (mm := re.match(r'^(?:(?:public|meta|private) )*import (QS\.[.\w]+)', line))}
rev = defaultdict(set)
for m, ims in mods.items():
    for i in ims:
        rev[i].add(m)

def skip(n, m):  # X313's eleven deleted edges, as in static.py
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

m273, peak = {}, {}
with open('swarm/M273/modules.tsv') as f:
    for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'):
        t = fl(r['elapsed_s'])
        m273[r['module']] = t if r['meas_status'] == 'ok' else max(t, fl(r['rec_max_s']))
        peak[r['module']] = max(fl(r['peak_rss_gb']), fl(r['rec_peak_gib']))
x315, edited = {}, set()
with open('swarm/X315/build.txt') as f:
    for line in f:
        mm = re.match(r'^\w+ ([\d.]+) (edited|other) (QS\.\S+)', line)
        if mm:
            x315[mm.group(3)] = float(mm.group(1))
            if mm.group(2) == 'edited':
                edited.add(mm.group(3))

def closure(seeds, cut):
    seen, todo = set(), list(seeds)
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        seen.add(x)
        todo += [y for y in mods.get(x, ()) if not (cut and skip(x, y))]
    return seen

def users_in(start, within):
    seen, todo = set(), [start]
    while todo:
        x = todo.pop()
        if x not in seen and x in within:
            seen.add(x)
            todo += rev.get(x, ())
    return seen

affected = set()
for e in edited:
    affected |= users_in(e, set(mods))
def w(m):
    c = m273.get(m, 20.0)
    if m in affected:
        c = x315.get(m, min(c, 60.0))
    return c

CURVE = 'QS.Lib.ClockCurveExclusionCurve'
P25, P26 = 'QS.Proofs.ClockCurveExclusion', 'QS.Proofs.CubicFirstExclusion'
c44 = closure(['QS.Proofs.PressureRigidity'], True)
new25 = closure([P25], True)            # what the new route may reuse: 25's proof after the cut
old25 = closure([P25], False)
cut = old25 - new25
down = {m for m in old25 if CURVE in closure([m], False)}
def strip(s):
    s = re.sub(r'/-.*?-/', '', s, flags=re.S)
    return re.sub(r'--.*', '', s)
names_curve = {m for m in down if re.search(r'(?<![\w.])Curve\b|\bClockCurve\.Curve\b|\bEndPlace\b', strip(src[m]))}
HEAVY = 1000.0

print('M329 NL2b static map. Counts are exact over import headers and text; seconds are heuristic (static.py model).')
print(f'closure of 25 now {len(old25)}, after the cut {len(new25)}, cut {len(cut)}')
print(f'downstream of Curve: {len(down)}; after the cut {len(down & new25)}; of these naming Curve {len(names_curve & new25)}')
heavy_down = sorted((m for m in down & new25 if w(m) >= HEAVY), key=lambda m: -w(m))
print('\n1. Heavy modules (>= 1000 s) downstream of Curve that the new route keeps, and whether they name Curve')
for m in heavy_down:
    print(f'  {w(m):8.0f} s {peak.get(m,0):6.0f} GB  names Curve: {"yes" if m in names_curve else "no ":3}  {m}')

print('\n2. Modules of the new route that name Curve (re-basing candidates): rebuild scope of an edit, after the cut')
rows = []
for m in sorted(names_curve & new25):
    us = users_in(m, c44 | new25)
    hv = sorted((x for x in us if w(x) >= HEAVY), key=lambda x: -w(x))
    rows.append((len(us), sum(w(x) for x in us), m, [x.split('.')[-1] for x in hv]))
for n, s, m, hv in sorted(rows, key=lambda r: -r[0]):
    print(f'  {n:4d} mods {s:8.0f} s  own {w(m):7.0f} s  {m}  heavy: {",".join(hv[:4])}')
tot = sum(w(m) for m in names_curve & new25)
print(f'  total own seconds of these {len(names_curve & new25)} modules: {tot:.0f}')

print('\n3. Lines naming level five or a bound five in modules of the new route downstream of Curve')
pat = re.compile(r'rows\.2 5|C_eq 5|Q_eq 5|[CQ] (?:\(?[\w.]+\)? )?5\b|Quintic|five|Five|≤ 5\b|< 6\b|\+ ?1 ≤ 4|base_five|checked_five')
for m in sorted(down & new25):
    for i, line in enumerate(strip(src[m]).splitlines(), 1):
        if pat.search(line):
            print(f'  {m.split(".")[-1]}:{i}: {line.strip()[:150]}')

print('\n4. Modules in the cut downstream of Curve (leave with X313\'s cut)')
print('  ' + ' '.join(sorted(x.split('.')[-1] for x in cut & down)))
print('\n5. Modules of 26\'s proof outside 25\'s closure')
c26 = closure([P26], True) - old25
print('  ' + ' '.join(sorted(x.split('.')[-1] for x in c26 if 'CubicFirst' in x or 'ParticularAlg' in x)[:40]))
print('\nPASS. Static only.')
