"""Referee log of the numeric inputs used by the M273 analysis, one JSON array per line.

Run on the stripped transfer. Keep the profiler's printed exponential lines separate
from the parsed counters. No arbitrary Lean output, paths, or environment variables.
"""
import json
import re
from hashlib import sha256
from pathlib import Path

here = Path(__file__).resolve().parent
source = here.parents[2] / 'scratch/M273/main'
groups = ('modules', 'calib_prof', 'calib_plain')
node = 'host restart cpu_model threads job'.split()
main = 'rc wall user sys maxrss_kb anon_peak_kb'.split()
header = 'rc wall user sys'.split()
failed = 'started finished running_at_start running_at_end'.split()


def emit():
    rows = []
    nodes = []
    labels = []
    for group in groups:
        for path in sorted((source/group).glob('*.json')):
            r = json.loads(path.read_text())
            n = [r[k] for k in node]
            if n not in nodes:
                nodes.append(n)
            a, h = r['main'], r.get('header')
            p = a.get('profile') or {}
            for label in p:
                if label not in labels:
                    labels.append(label)
            tail = [s for s in a.get('output_tail','').splitlines()
                    if re.fullmatch(r'\t[^/\t]+ [\d.]+e[+-]?\d+m?s', s)]
            rows.append([group, r['module'], r['sha256'], nodes.index(n), r['status'],
                         [a[k] for k in main], [h[k] for k in header] if h else [],
                         [r[k] for k in failed] if a['rc'] else [], p, tail])
    assert len(rows) == 4296+16+16
    labels.sort()
    print(json.dumps(dict(columns='group module sha256 node_index status main header failed profile tail'.split(),
                          node=node, nodes=nodes, main=main, header=header, failed=failed, profile=labels,
                          calibration_sha256=sha256((source/'calib_tasks.txt').read_bytes()).hexdigest())))
    for row in rows:
        row[-2] = [row[-2].get(k) for k in labels]
        print(json.dumps(row, separators=(',', ':')))


def restore(dest):
    """Recreate only the fields read by the analysis and table builders in a fresh directory."""
    for group in groups:
        (dest/group).mkdir(parents=True)
    tasks = {s.split()[0]:s.split()[2] for s in (here.parent/'cluster/tasks_main.txt').read_text().splitlines()
             if s.strip() and not s.startswith('#')}
    with (here/'measurement.txt').open() as f:
        info = json.loads(next(f))
        for line in f:
            group, name, digest, ix, status, a, h, stop, p, tail = json.loads(line)
            assert group in groups and tasks[name] == digest and re.fullmatch(r'QS[.\w]*', name)
            r = dict(zip(node, info['nodes'][ix]))
            r.update(module=name, status=status, sha256=digest, main=dict(zip(main,a)), header=dict(zip(header,h)))
            r.update(zip(failed,stop))
            r['main']['profile'] = {k:v for k,v in zip(info['profile'],p) if v is not None}
            r['main']['output_tail'] = '\n'.join(tail)
            (dest/group/(name+'.json')).write_text(json.dumps(r))
    return info['calibration_sha256']


if __name__ == '__main__':
    emit()
