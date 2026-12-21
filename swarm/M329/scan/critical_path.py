#!/usr/bin/env python3
"""M329 NL2b §5.2: wall-time lower bound of merge 1 (an edit to Curve, old route present).

usage (repository root): swarm/sw run M329 swarm/M329/scan/critical_path.py > swarm/M329/scan/critical_path.txt

The cost model and the graph come from swarm/M329/scan/map.py, the same as coexist.py. Among the users of `Curve` in the
closure of 44, the longest import chain weighted by module seconds is a lower bound on the wall time with
unlimited cores. Static and heuristic: it ignores Lake's own overhead and assumes that each module builds on one
core.
"""
import sys
from functools import lru_cache
src = open('swarm/M329/scan/map.py').read().split("CURVE = 'QS.Lib.ClockCurveExclusionCurve'")[0]
g = {}
exec(compile(src, 'map_head', 'exec'), g)
closure, users_in, w, peak, mods = g['closure'], g['users_in'], g['w'], g['peak'], g['mods']
sys.setrecursionlimit(100000)
c44_now = closure(['QS.Proofs.PressureRigidity'], False)
c44_cut = closure(['QS.Proofs.PressureRigidity'], True)
CURVE = 'QS.Lib.ClockCurveExclusionCurve'
for label, c44 in (('now (old route present)', c44_now), ('after the cut', c44_cut)):
    S = users_in(CURVE, c44)
    @lru_cache(maxsize=None)
    def fin(m):  # earliest finish of m, counting only rebuilt modules (others are already built)
        deps = [d for d in mods.get(m, ()) if d in S]
        return w(m) + max((fin(d) for d in deps), default=0.0)
    end = max(S, key=fin)
    path, m = [], end
    while True:
        path.append(m)
        deps = [d for d in mods.get(m, ()) if d in S]
        if not deps:
            break
        m = max(deps, key=fin)
    total = sum(map(w, S))
    print(f'{label}: {len(S)} modules, {total:.0f} s CPU; critical path {fin(end):.0f} s ({fin(end)/3600:.2f} h), '
          f'{len(path)} modules, ends at {end.split(".")[-1]}')
    heavy = [(x.split('.')[-1], round(w(x))) for x in reversed(path) if w(x) >= 300]
    print('   heavy on the path (>= 300 s):', heavy)
    for cores in (32, 64):
        print(f'   {cores} cores: wall >= max(critical path, CPU/cores) = {max(fin(end), total/cores)/3600:.2f} h')
    fin.cache_clear()
print('PASS. Static only.')

# The m4 job: after the Curve edit, `lake build` of two targets. If nothing is cut off, it rebuilds the users of
# Curve inside the closure of the targets.
targets = ['QS.Data.ClockSylvesterTests', 'QS.Lib.ClockDivergentCheck']
ct = closure(targets, False)
S = users_in(CURVE, ct)
@lru_cache(maxsize=None)
def fin2(m):
    return w(m) + max((fin2(d) for d in mods.get(m, ()) if d in S), default=0.0)
tot = sum(map(w, S))
print(f'\nm4 targets {[t.split(".")[-1] for t in targets]}: {len(S)} modules rebuilt if no cutoff, {tot:.0f} s CPU, '
      f'critical path {max(map(fin2, S)):.0f} s; 32 cores: wall >= {max(max(map(fin2, S)), tot/32)/3600:.2f} h '
      f'(limit 3 h); peak {max(peak.get(x, 0) for x in S):.0f} GB')

# The critical path of merge 1 (old route present), module by module, and for each module whether its source names
# `Curve`. A decoupling (D0) edge must be cut where the path leaves the modules that name Curve.
S = users_in(CURVE, c44_now)
@lru_cache(maxsize=None)
def fin3(m):
    return w(m) + max((fin3(d) for d in mods.get(m, ()) if d in S), default=0.0)
m = max(S, key=fin3)
path = []
while True:
    path.append(m)
    deps = [d for d in mods.get(m, ()) if d in S]
    if not deps:
        break
    m = max(deps, key=fin3)
src_all = g['src']
print('\ncritical path from Curve (first) to the top (last): seconds, names `Curve`?')
for x in reversed(path):
    names = bool(__import__('re').search(r'\bCurve\b', src_all.get(x, '')))
    print(f'  {w(x):7.0f}  {"C" if names else "-"}  {x}')
