"""X313's cut (rounds/R25/X313_ending/static.py §1) on this tree, and two uses of it.

    python3 swarm/M332/tools/cut.py imports Mod...   the cut modules in the import closure of Mod...
    python3 swarm/M332/tools/cut.py rebuild Mod      the reverse closure of Mod with its recorded costs
                                                     (census module_costs.txt), heavy ones listed
"""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
mods = {}
for f in (ROOT / 'lean-pressure/QS').rglob('*.lean'):
    m = 'QS.' + '.'.join(f.relative_to(ROOT / 'lean-pressure/QS').with_suffix('').parts)
    mods[m] = set(re.findall(r'^(?:(?:public|meta|private) )*import (QS\.[.\w]+)', f.read_text(), re.M))


def skip(n, m):  # static.py: X313's eleven deleted import edges
    if n == 'QS.Proofs.QuarticRigidity':
        return m.endswith('QuarticRigidityMoving')
    if n == 'QS.Proofs.ClockCurveExclusionFilters':
        return 'ClockHarmonic' in m or 'ClockDiskInputFive' in m
    if n == 'QS.Lib.ClockEndBalanceBounded':
        return 'ClockBounded' in m or 'ClockDiskInputFive' in m
    return False


def closure(seeds, cut):
    seen, todo = set(), list(seeds)
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo += [y for y in mods.get(x, ()) if not (cut and skip(x, y))]
    return seen


tops = ['QS.Proofs.PressureRigidity', 'QS.Proofs.Rigidity']
CUT = closure(tops, False) - closure(tops, True)

if __name__ == '__main__':
    print(len(CUT), 'modules in the cut')
    if sys.argv[1] == 'imports':
        hit = closure(sys.argv[2:], False) & CUT
        print('cut modules imported:', sorted(hit) or 'none')
    elif sys.argv[1] == 'rebuild':
        rev = {}
        for m, s in mods.items():
            for t in s:
                rev.setdefault(t, set()).add(m)
        seen, todo = set(), [sys.argv[2]]
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo += list(rev.get(x, ()))
        cost = {r['module']: r for r in csv.DictReader(
            open(ROOT / 'rounds/R25/lean_redundancy_census/module_costs.txt'), delimiter='\t')}
        for r in cost.values():
            r['cost_s'], r['peak_gb'] = (float(r[k] or 0) for k in ('cost_s', 'peak_gb'))
        tot = sum(cost[m]['cost_s'] for m in seen if m in cost)
        print(len(seen), 'modules rebuilt (including itself),', sum(m in cost for m in seen),
              'with census costs, total %.0f module-seconds' % tot,
              '; in the cut: %d (%.0f s)' % (len(seen & CUT), sum(cost[m]['cost_s'] for m in seen & CUT if m in cost)))
        rows = sorted(((cost[m]['cost_s'], cost[m]['peak_gb'], m) for m in seen if m in cost
                       and (cost[m]['cost_s'] >= 600 or cost[m]['peak_gb'] >= 50)), reverse=True)
        print('heavy (≥ 600 s or ≥ 50 GB): seconds, peak GB, module, in the cut')
        for c, p, m in rows:
            print('  %7.0f %6.1f  %s%s' % (c, p, m, '  CUT' if m in CUT else ''))
        missing = sorted(m for m in seen if m not in cost)
        print('without census cost:', len(missing), missing[:30])
