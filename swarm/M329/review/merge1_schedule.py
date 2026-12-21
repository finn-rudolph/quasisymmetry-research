#!/usr/bin/env python3
"""Referee check of NL2b §5.2 (merge 1): critical path under alternative module times, and the memory of modules
that an unlimited-core ASAP schedule runs at the same time.

usage (repository root): swarm/sw run M329 swarm/M329/review/merge1_schedule.py > swarm/M329/review/merge1_schedule.txt

Graph and cost model: the lane's swarm/M329/scan/map.py head (same as critical_path.py). Static.
"""
import sys
src = open('swarm/M329/scan/map.py').read().split("CURVE = 'QS.Lib.ClockCurveExclusionCurve'")[0]
g = {}
exec(compile(src, 'map_head', 'exec'), g)
closure, users_in, w0, peak, mods = g['closure'], g['users_in'], g['w'], g['peak'], g['mods']
sys.setrecursionlimit(100000)
CURVE = 'QS.Lib.ClockCurveExclusionCurve'
S = users_in(CURVE, closure(['QS.Proofs.PressureRigidity'], False))
PS, PI = 'QS.Proofs.ClockProfileSteps', 'QS.Proofs.ClockProfileIdentity'
DC, SY = 'QS.Lib.ClockDivergentCheck', 'QS.Data.ClockSylvesterTests'
print(f'merge 1 set: {len(S)} modules, {sum(map(w0, S)):.0f} s CPU (lane model)')
# Successful Lake builds of record (wall, including import): X273 symbolic 33403879 and parameter 33424951 /
# integrated 33440778 (rounds/R24/cluster_out/X273_*); m4 33921400 (rounds/R25/cluster_out/M329_m4).
variants = {
    'lane model (ProfileSteps = M273 timeout 7,204 s; Identity 10,621 s)': {},
    'max successful of record (Steps 4,439 s; Identity 10,621 s)': {PS: 4438.71, PI: 10620.99},
    'min successful of record (Steps 3,676 s; Identity 7,672 s)': {PS: 3675.67, PI: 7672.18},
    'lane model, with m4\'s times for SylvesterTests 3,355 s and DivergentCheck >= 5,339 s': {SY: 3355.0, DC: 5339.0},
}
def schedule(over):
    w = lambda m: over.get(m, w0(m))
    fin = {}
    def f(m):
        if m not in fin:
            fin[m] = w(m) + max((f(d) for d in mods.get(m, ()) if d in S), default=0.0)
        return fin[m]
    for m in S:
        f(m)
    return w, fin
for label, over in variants.items():
    w, fin = schedule(over)
    end = max(S, key=fin.get)
    print(f'\n{label}:\n  critical path {fin[end]:.0f} s = {fin[end]/3600:.2f} h (ends at {end.split(".")[-1]})')
    # longest path through each heavy module
    for m in sorted((x for x in S if w(x) >= 1000), key=lambda x: -w(x)):
        st = fin[m] - w(m)
        print(f'    {m.split(".")[-1]:38s} own {w(m):7.0f} s  ASAP start {st:7.0f} s  finish {fin[m]:7.0f} s  peak {peak.get(m,0):5.0f} GB')
    # memory of modules running at the same time under the ASAP schedule (unlimited cores)
    ev = sorted({fin[m] - w(m) for m in S} | {fin[m] for m in S})
    best = (0.0, 0.0, [])
    for t in ev:
        run = [m for m in S if fin[m] - w(m) <= t < fin[m]]
        tot = sum(peak.get(m, 0) for m in run)
        if tot > best[0]:
            best = (tot, t, run)
    tot, t, run = best
    big = sorted(((peak.get(m, 0), m.split('.')[-1]) for m in run), reverse=True)[:6]
    print(f'  ASAP concurrent peak {tot:.0f} GB at t = {t:.0f} s: {big}')
print('\nDone. Static model; module times differ between nodes (m4 on node2008: DivergentCheck 3.4x the model).')
