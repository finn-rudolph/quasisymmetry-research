"""Tabulate profiling intervals and exact visit counts. Run after verify.py."""
import csv
import os
from collections import Counter, defaultdict

from baseline import born
from generate import input_modules, project, scratch
from verify import compare, graph, require


def family(module):
    stem = module.split('.')[-1]
    for key in ('TransverseInv', 'QuarticRigidity', 'RankMixed', 'RankRows'):
        if stem.startswith(key):
            return key
    return module.split('.')[1] if module != "QS" else "root"


def detail():
    marks, durations, pairs, modules, axs = {}, {}, {}, {}, []
    for line in (scratch / 'profile.detail').read_text().splitlines():
        x = line.split('\t')
        if x[0] == "MARK":
            stat = x[3].rsplit(')', 1)[1].split()
            m = marks[x[1]] = dict(t=int(x[2])/1e9, minor=int(stat[7]), major=int(stat[9]),
                                   cpu=(int(stat[11])+int(stat[12]))/os.sysconf("SC_CLK_TCK"),
                                   start=int(stat[19])/os.sysconf("SC_CLK_TCK"))
        elif x[0] == "MODULE":
            modules[x[1]] = (int(x[2]), int(x[3]), int(x[4]), x[5], int(x[6]), int(x[7]), int(x[8]))
        elif x[0] == "PAIR":
            pairs[x[1]] = tuple(map(int, x[2:]))
        elif x[0] == "AXNS":
            axs.append(int(x[1]))
        elif x[0] == "ROOT":
            durations[x[1]] = int(x[2])
        else:
            k, v = line.split(':', 1)
            m[k] = int(v.split()[0])
    return marks, durations, pairs, modules, axs


def elapsed(a, b):
    return [b[k]-a[k] for k in ['t','cpu','read_bytes','major','minor']]


def show_time(marks):
    with (scratch / 'profile.csv').open() as f:
        samples = list(csv.DictReader(f))
    audit = [r for r in samples if r["kind"] == "audit"]
    require(bool(audit), "need Linux observer samples")
    offset = float(audit[0]['sec']) - float(audit[0]['mono'])
    require(abs(offset - float(audit[-1]['sec']) + float(audit[-1]['mono'])) < .01, "suspend during run")
    start = marks['start']['start'] - offset
    print((scratch / 'profile.time').read_text().strip())
    print("launcher birth to output mtime, s",
          "%.3f" % ((scratch/'profile.out').stat().st_mtime - born(scratch/'profile.time')))
    print(f"Lean start (monotonic seconds) {start:.3f}, boot-minus-monotonic {offset:.3f}")
    for kind in ('timeout','env','lock','audit'):
        rows = [r for r in samples if r["kind"] == kind]
        if rows:
            print("observer", kind, "start", rows[0]['start'], "last sample", rows[-1]['sec'])
    print("Phase counters through marks, CPU at clock tick resolution")
    print("phase wall_s cpu_s read_MiB major minor ending_HWM_KiB RSS_KiB anon_KiB file_KiB virtual_KiB")
    last = dict(t=start, cpu=0, read_bytes=0, minor=0, major=0)
    phases = defaultdict(lambda: [0]*5)
    for label, m in marks.items():
        delta = elapsed(last, m)
        if label == 'start':
            cat = "setup"
        elif label == 'end':
            cat = "write"
        elif label.startswith('after '):
            cat = "walks"
        elif label.startswith("hit "):
            cat = "ref trials"
        elif label.startswith("done "):
            cat = "hit trials"
        elif label.startswith("ref ") or label == 'graph':
            cat = "extra"
        else:
            cat = "other loop"
        phases[cat] = [x+y for x,y in zip(phases[cat], delta)]
        if label in ("start", "write", "end", "graph") or cat in ("walks", "ref trials", "hit trials"):
            interval = {"write": "last loop segment", "end": "file write"}.get(label, label)
            interval = interval.replace("hit ", "reference ").replace("done ", "reused ")
            print(interval, "%.4f %.2f %.3f %d %d" % (*delta[:2], delta[2]/2**20, *delta[3:]),
                  *(m[k] for k in ["VmHWM","VmRSS","RssAnon","RssFile","VmSize"]))
        last = m
    for label, d in phases.items():
        print("sum", label, "%.4f %.2f %.3f %d %d" % (*d[:2], d[2]/2**20, *d[3:]))
    print("seconds through output", "%.4f" % (marks["end"]["t"]-start))
    print("observer lane deltas (nearest audit samples), pg refaults, pages reclaimed, PSI seconds")
    sample = lambda t: min(audit, key=lambda r: abs(float(r['mono'])-t))
    for label, a, b in [('setup', start, marks['start']['t']),
                        ('loop+write', marks['start']['t'], marks['end']['t']),
                        ('post', marks['end']['t'], marks['graph']['t'])]:
        x, y = sample(a), sample(b)
        print(label, x['mono'], y['mono'],
              *(int(y[k])-int(x[k]) for k in ['refault','steal']),
              *('%.3f' % ((int(y[k])-int(x[k]))/1e6) for k in ['io','memory','cpu_wait']))
    loop = [r for r in audit if float(r['mono']) <= marks['end']['t']]
    peak = max(loop, key=lambda r: int(r["VmRSS"]))
    print("highest RSS sample, elapsed seconds, RSS, anon and file KiB",
          "%.3f" % (float(peak['mono'])-start), peak['VmRSS'], peak['RssAnon'], peak['RssFile'])
    print("largest observer gap through output, s",
          "%.3f" % max(float(b['mono'])-float(a['mono']) for a,b in zip(loop,loop[1:])))
    for key in ['VmRSS','RssAnon','RssFile','cgbytes','cgfile']:
        print("sampled max", key, max(int(r[key]) for r in loop))
    print('sampled min available KiB', min(int(r['avail']) for r in loop))


def counts(nodes, walks, modules, ax, durations, pairs):
    require(list(modules)==input_modules(), 'module order')
    require(list(durations)==list(walks), 'root order')
    vals = defaultdict(Counter)
    for name, (n, t, *_) in modules.items():
        v = vals[family(name)]
        v['modules'] += 1
        v['AX'] += n
        v['ax_ns'] += t
        path = project/'.lake/build/lib/lean'/name.replace('.', '/')
        for suffix in ['.olean','.olean.private','.olean.server']:
            part = path.with_suffix(suffix)
            if part.exists():
                v[suffix] += part.stat().st_size
    hits = Counter(n for visited, _ in walks.values() for n in visited)
    for n, (m, degree, _, ds) in nodes.items():
        v = vals[family(m)]
        v['nodes'] += 1
        v['arcs'] += len(ds)
        v['allArcs'] += degree
        v['visits'] += hits[n]
    print("\nGroups by module basename, then by directory, no overlaps")
    fields = 'modules AX ax_ns .olean .olean.private .olean.server nodes arcs allArcs visits'.split()
    print('group', *fields)
    for label,v in [*sorted(vals.items()), ('TOTAL',sum(vals.values(),Counter()))]:
        print(label, *(v[k] for k in fields))
    print('histogram distinct declarations by number of root walks', sorted(Counter(hits.values()).items()))
    for prefix in ('TransverseInv','QuarticRigidity'):
        print(prefix, "root multiplicities", sorted(Counter(
            hits[n] for n,row in nodes.items() if family(row[0]) == prefix).items()))
    print("total emitted dependency edges with repeats", sum(hits[n]*row[1] for n,row in nodes.items()))
    print("sum walk seconds", sum(durations.values())/1e9)
    print("sum collectAxioms seconds", sum(ax.values())/1e9)
    print("private printed name count, time in collectAxioms, seconds",
          sum(n.startswith('_private.') for m,n in ax),
          sum(t for (m,n),t in ax.items() if n.startswith('_private.'))/1e9)
    print("\nTop 20 collectAxioms calls, ns")
    for (m,n),t in Counter(ax).most_common(20):
        print(t, m, n)
    print("\nProof walk scaling (exact counts, instrumented timings)")
    print("root,visited,first_visits,TransverseInv,QuarticRigidity,all_edges,walk_ns")
    for n, (vis, new) in walks.items():
        freq = Counter(family(nodes[k][0]) for k in vis)
        print(n, len(vis), len(new), freq['TransverseInv'], freq['QuarticRigidity'],
              sum(nodes[k][1] for k in vis), durations[n], sep=',')
    print("\nMatched original and cached repeat (ns)")
    for root, ts in pairs.items():
        print(root, *ts)


def main():
    proof, rows, totals = compare(["profile"])
    nodes, walks = graph(proof, rows)
    marks, durations, pairs, modules, axs = detail()
    require(len(axs) == len(rows), "AX clock count")
    ax = dict(zip(rows, axs))
    t = Counter()
    for (m, name), value in ax.items():
        t[m] += value
    for m, (n, ns, _, _, *_) in modules.items():
        require(n == totals[m] and ns == t[m], "AX time alignment " + m)
    show_time(marks)
    counts(nodes, walks, modules, ax, durations, pairs)


if __name__ == "__main__":
    main()
