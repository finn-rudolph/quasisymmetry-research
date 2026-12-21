#!/usr/bin/env python3
"""M329 NL2b §3.1: static check of the splits, and of level5's one suspicious hit.

usage (repository root): swarm/sw run M329 swarm/M329/scan/split_check.py > swarm/M329/scan/split_check.txt

Import headers only. For each module that holds a P5 root of job level5, the import closure is intersected with
X313's 101 cut modules, now and after the §3.1 splits. The splits are simulated by changing edges: Local imports
Bounded's three public imports in place of Bounded, and the new FullExclude imports Spin only.
It also checks whether 24's proof can reach `QS.Lib.ClockHarmonicInput`, the module that level5 names for
`jetVars.eq_1`.
"""
import os, re
from collections import defaultdict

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
cut = []
for ln in open('swarm/X313/price.txt'):
    if ln.startswith('by home'):
        break
    mm = re.match(r'^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)', ln)
    if mm:
        cut.append(mm.group(1))
assert len(cut) == 101, len(cut)
cut = set(cut)

BOUNDED = 'QS.Lib.ClockEndBalanceBounded'
LOCAL = 'QS.Proofs.ClockCurveExclusionLocal'
SPIN = 'QS.Proofs.ClockCurveExclusionSpin'
CORE = ['QS.Lib.ClockEndBalanceFullEnd', 'QS.Lib.ClockEndBalanceMatch', 'QS.Lib.ClockEndBalanceIntegerInput']
for c in CORE:
    assert c in mods[BOUNDED], c

def closure(tops, split):
    seen, st = set(), list(tops)
    while st:
        x = st.pop()
        if x in seen:
            continue
        seen.add(x)
        ims = set(mods.get(x, ()))
        if split and x == LOCAL:
            ims = (ims - {BOUNDED}) | set(CORE)
        st.extend(ims)
    return seen

rev = defaultdict(set)
for m, ims in mods.items():
    for i in ims:
        rev[i].add(m)
print('importers of Bounded:', sorted(rev[BOUNDED]))
print('importers of Filters:', sorted(rev['QS.Proofs.ClockCurveExclusionFilters']))
print('kept modules importing a cut module directly:',
      sorted(m for m in mods if m not in cut and mods[m] & cut))

roots = {  # module of each P5 root in level5.txt (hits 0 or the P6 type-only hit)
    'Local (k_pole, divergent_*, finite_bounds, ordinary_table, small_regular, ...)': [LOCAL],
    'Spin (Full.filter, Slow.filter)': [SPIN],
    'FullExclude (new; imports Spin)': [SPIN],
    'Cases (bounded_conic, Full.common)': ['QS.Lib.ClockCurveExclusionCases'],
    'Conic, Sinusoid': ['QS.Lib.ClockCurveExclusionConic', 'QS.Lib.ClockCurveExclusionSinusoid'],
    'Profiles (SmallType)': ['QS.Lib.ClockCurveExclusionProfiles'],
    'StationaryEnd': ['QS.Lib.ClockEndBalanceStationaryEnd'],
    'BoundedCore (= Bounded public imports)': CORE,
    'FullEnd, FullBounds, CalmFirst, CalmBounds': ['QS.Lib.ClockEndBalanceFullEnd', 'QS.Lib.ClockEndBalanceFullBounds',
                                                  'QS.Lib.ClockEndBalanceCalmFirst', 'QS.Lib.ClockEndBalanceCalmBounds'],
    'TiltPole, EnvelopeEnd': ['QS.Lib.ClockCurveExclusionTiltPole', 'QS.Lib.ClockEndBalanceEnvelopeEnd'],
    'CubicFirstExclusionTaylor, Arc': ['QS.Proofs.CubicFirstExclusionTaylor', 'QS.Proofs.CubicFirstExclusionArc'],
    '24 proof': ['QS.Proofs.ActiveClockField'],
    '20 proof': ['QS.Proofs.ParticularAlgebraicity'],
    '28 proof': ['QS.Proofs.IndependentClockExclusion'],
}
print('\nimport closure meets the cut (modules): now | after the splits')
bad = 0
for name, tops in roots.items():
    miss = [t for t in tops if t not in mods]
    if miss:
        print(f'  {name}: MISSING {miss}')
        bad += 1
        continue
    a, b = closure(tops, False) & cut, closure(tops, True) & cut
    print(f'  {name:75s} {len(a):3d} | {len(b):3d}' + (f'   still: {sorted(b)[:4]}' if b else ''))
    bad += bool(b)
c24 = closure(['QS.Proofs.ActiveClockField'], False)
print('\n24 proof closure:', len(c24), 'modules; contains QS.Lib.ClockHarmonicInput:', 'QS.Lib.ClockHarmonicInput' in c24,
      '; contains QS.Lib.ActiveClockFieldPilot (defines jetVars):', 'QS.Lib.ActiveClockFieldPilot' in c24)
print('QS.Lib.ClockHarmonicInput in cut:', 'QS.Lib.ClockHarmonicInput' in cut)
print('PASS' if bad == 0 else f'FAIL {bad}', '(static, import headers only)')

# Kept modules outside 25's route that import the cut directly: which cut modules, and are they in the closure of
# the top (QS.Proofs.PressureRigidity, "44", as in map.py)?
c44 = closure(['QS.Proofs.PressureRigidity'], False)
print('\nkept importers of the cut: in closure of 44? | cut imports')
for m in sorted(x for x in mods if x not in cut and mods[x] & cut):
    print(f'  {m:50s} {str(m in c44):5s} | {sorted(mods[m] & cut)}')

# `QS.ClockCurve.Curve.Rates.stationary` (level5 NOT FOUND under my guessed names) is needed by stationary_parameters5.
RO = 'QS.Lib.ClockEndBalanceRatesOrigin'
print(f'\n{RO}: in cut {RO in cut}; in closure of BoundedCore {RO in closure(CORE, False)}; '
      f'its closure meets the cut in {len(closure([RO], False) & cut)} modules')

# Which modules of classify5's inputs does BoundedCore already import (else BoundedP5 imports them directly)?
cc = closure(CORE, False)
for m in ['QS.Lib.ClockEndBalanceStationaryEnd', 'QS.Lib.ClockEndBalanceFullEnd', 'QS.Lib.ClockEndBalanceFullBounds',
          'QS.Lib.ClockEndBalanceCalmFirst', 'QS.Lib.ClockEndBalanceCalmBounds', 'QS.Lib.ClockCurveExclusionTiltPole',
          'QS.Lib.ClockCurveExclusionCases', 'QS.Lib.ClockCurveExclusionProfiles']:
    print(f'  in BoundedCore closure: {str(m in cc):5s} {m}')
