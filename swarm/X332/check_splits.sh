#!/usr/bin/env bash
# M329's import scan assumes the unsplit Bounded header. Check that
# precondition on BoundedCore, then test the actual (unsimulated) graph.
set -euo pipefail
{
    sed "s/in mods\[BOUNDED\]/in mods[BOUNDED + 'Core']/" swarm/M329/scan/split_check.py
    cat <<'PY'

roots.update({
    'Actual core': [BOUNDED + 'Core'],
    'Actual Full.exclude': ['QS.Proofs.ClockCurveExclusionFullExclude'],
    'Subarc': ['QS.Lib.PressureSubarc'],
})
if 'QS.Proofs.ConicCubicFrequency' in mods:
    roots['25F'] = ['QS.Proofs.ConicCubicFrequency']
print('\nActual P5 import closures')
old = cut | {BOUNDED, LOCAL + 'Six', 'QS.Proofs.ClockCurveExclusionFilters'}
for name, tops in roots.items():
    c = closure(tops, False)
    assert c <= mods.keys(), (name, c - mods.keys())
    assert not c & old, (name, c & old)
    if name in ('25F', 'Subarc'):
        assert 'QS.Lib.ClockCurveExclusionCurve' not in c
    print(name, len(c), 'modules, no old-route imports')
assert bad == 0
print('PASS')
PY
} | swarm/sw run X332 -
