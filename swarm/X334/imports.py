"""Static check and list of stage A targets. Run at checkout root via swarm/sw run X334."""
from pathlib import Path
import re
import csv
from collections import defaultdict

graph = {}
users = defaultdict(set)
for f in Path("lean-pressure/QS").rglob("*.lean"):
    m = '.'.join(f.with_suffix('').parts[1:])
    with f.open() as src:
        graph[m] = {m1[1] for l in src if
                    (m1 := re.match(r'^(?:(?:public|meta|private) )*import (QS\.[.\w]+)', l))}
    for n in graph[m]:
        users[n].add(m)


def closure(start, edges=graph):
    seen, todo = set(), [start]
    while todo:
        n = todo.pop()
        if n not in seen:
            seen.add(n)
            todo.extend(edges[n])
    return seen


cut = set()
for l in open("swarm/X313/price.txt"):
    if l.startswith('by home'):
        break
    if mm := re.match(r'^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)', l):
        cut.add(mm[1])
assert len(cut) == 101
old = cut | {"QS.Lib.ClockEndBalanceBounded", "QS.Proofs.ClockCurveExclusionLocalSix",
             "QS.Proofs.ClockCurveExclusionFilters"}
for m in sorted(graph):
    if (m.endswith(('P5', 'EarlyPairConic', 'CubicPairConic', 'CubicFirstConic', 'BoundedCore',
                    'ClockCurveExclusionFullExclude', 'ClockCurveExclusionLocal', 'ConicCubicFrequency'))
            or m.startswith('QS.Lib.ClockConic')):
        c = closure(m)
        print(m, len(c), 'old imports', c & old)
        assert not c & old

down = closure("QS.Lib.ClockCurveExclusionCurve", users)
heavy = set()
with open("swarm/M273/modules.tsv") as f:
    for row in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'):
        m = row['module']
        if m not in down:
            continue
        if (float(row['elapsed_s'] or 0) > 180 or float(row['peak_rss_gb'] or 0) > 16
                or (row['meas_status'] != 'ok' and float(row['rec_max_s'] or 0) > 180)):
            heavy.add(m)
cheap = down - set().union(*(closure(m, users) for m in heavy))
print('Downstream', len(down), 'stage A', len(cheap), 'heavy', *sorted(heavy))
print('Targets', *sorted(m for m in cheap if not users[m] & cheap))
for m in sorted(down - cheap):
    if (Path('lean-pressure/scratch/edited').is_file() and
            m in Path('lean-pressure/scratch/edited').read_text().split()):
        print('Deferred', m, *sorted(closure(m) & heavy))
