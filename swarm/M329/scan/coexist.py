#!/usr/bin/env python3
"""M329: rebuild scope of an edit to one 25 file while the old route still builds (no cut), versus after the cut.

usage (repository root): swarm/sw run M329 swarm/M329/scan/coexist.py > swarm/M329/scan/coexist.txt
Same cost model as swarm/M329/scan/map.py (static.py's). Static only; heuristic seconds.
"""
import importlib.util, sys
spec = importlib.util.spec_from_file_location('m', 'swarm/M329/scan/map.py')
src = open('swarm/M329/scan/map.py').read().split("CURVE = 'QS.Lib.ClockCurveExclusionCurve'")[0]
g = {}
exec(compile(src, 'map_head', 'exec'), g)
closure, users_in, w, peak, mods = g['closure'], g['users_in'], g['w'], g['peak'], g['mods']
c44_now = closure(['QS.Proofs.PressureRigidity'], False)
c44_cut = closure(['QS.Proofs.PressureRigidity'], True)
files = ['QS.Lib.ClockCurveExclusionCurve', 'QS.Lib.ClockCurveExclusionModes', 'QS.Lib.ClockCurveExclusionDomain',
         'QS.Lib.ClockCurveExclusionFourth', 'QS.Lib.ClockCurveExclusionLow', 'QS.Lib.ClockCurveExclusionPullMap',
         'QS.Lib.ClockCurveExclusionScale', 'QS.Lib.ClockCurveExclusionShiftEquation', 'QS.Lib.ClockCurveExclusionUnit',
         'QS.Lib.ClockCurveExclusionFrameStep', 'QS.Lib.ClockCurveExclusionFrameDelta', 'QS.Lib.ClockCurveExclusionFrameFree',
         'QS.Lib.ClockCurveExclusionFrameEnd', 'QS.Lib.ClockDiskInputIncrements', 'QS.Lib.ClockDiskInputBase',
         'QS.Lib.ClockDiskInputCurve', 'QS.Lib.ClockDiskInputQ4Curve', 'QS.Lib.ClockDivergentRows',
         'QS.Lib.ClockEndBalanceBoundaryRows', 'QS.Lib.ClockEndBalanceSteepEnd', 'QS.Lib.ClockLeadingMatchInput',
         'QS.Lib.ClockPhaseSubstitution', 'QS.Lib.ClockZeroPlaceSlowInput', 'QS.Lib.ClockCurveExclusionCases',
         'QS.Lib.ClockCurveExclusionProfiles', 'QS.Lib.ClockCurveExclusionConic', 'QS.Lib.ClockCurveExclusionSinusoid',
         'QS.Lib.ClockEndBalanceStationaryEnd', 'QS.Lib.ClockEndBalanceBounded', 'QS.Lib.ClockEndBalanceFullEnd',
         'QS.Lib.ClockEndBalanceCalmFirst', 'QS.Lib.ClockEndBalanceCalmBounds',
         'QS.Proofs.ClockCurveExclusionLocal', 'QS.Proofs.ClockCurveExclusionSpin', 'QS.Proofs.ClockCurveExclusionFilters',
         'QS.Proofs.ClockCurveExclusion', 'QS.Proofs.CubicFirstExclusionTaylor', 'QS.Proofs.CubicFirstExclusion']
print('edit of one file: users in the closure of 44, old route intact | after the cut. Heavy = >= 1000 s (s, GB).')
for f in files:
    if f not in mods:
        print('  missing', f); continue
    a, b = users_in(f, c44_now), users_in(f, c44_cut)
    ha = sorted((x for x in a if w(x) >= 1000), key=lambda x: -w(x))
    pk = max((peak.get(x, 0) for x in a), default=0)
    print(f"  {f.split('.')[-1]:38s} now {len(a):4d} mods {sum(map(w,a)):8.0f} s peak {pk:4.0f} GB | cut {len(b):4d} mods {sum(map(w,b)):8.0f} s")
    if ha:
        print('      heavy now: ' + ', '.join(f"{x.split('.')[-1]} {w(x):.0f}/{peak.get(x,0):.0f}" for x in ha[:9]))
cut_down = (c44_now - c44_cut) & users_in('QS.Lib.ClockCurveExclusionCurve', c44_now)
print(f"\ncut modules downstream of Curve: {len(cut_down)}, {sum(map(w,cut_down)):.0f} s; heavy:",
      ', '.join(f"{x.split('.')[-1]} {w(x):.0f}/{peak.get(x,0):.0f}" for x in sorted(cut_down, key=lambda x: -w(x)) if w(x) >= 1000))
print('PASS. Static only.')
