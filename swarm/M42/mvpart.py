"""M42: mixed volume (generic supports, 0 added) of partially eliminated stage-9 systems of (AX)(i).
usage: mvpart.py 'a2v' 'a2v,a3v' ...   (comma-separated sets of variables kept as unknowns)"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elimlib
HERE = os.path.dirname(os.path.abspath(__file__))
E = elimlib.raw(9)
def mv(sups, tag):
    path = os.path.join(HERE, 'runs', 'mv_%s.txt' % tag)
    with open(path, 'w') as fh:
        fh.write('\n\n'.join('\n'.join(' '.join(map(str, e)) for e in s) for s in sups) + '\n')
    r = subprocess.run(['julia', '--startup-file=no', os.path.join(HERE, 'jl', 'mv.jl'), path], capture_output=True, text=True, timeout=3000)
    return (r.stdout.strip().replace('\n', ' | ') + r.stderr[-300:])
for arg in sys.argv[1:]:
    keep = tuple(a for a in arg.split(',') if a)
    polys, names, guards, elim, ctx = elimlib.eliminate(9, keep, E=E)
    xs = [n for n in elimlib.used(polys, names) if n not in elimlib.PARS]
    ix = [names.index(v) for v in xs]
    sups = []
    for f in polys:
        s = {tuple(m[i] for i in ix) for m in f.monoms()}
        s.add(tuple([0] * len(xs)))
        sups.append(sorted(s))
    print('keep', keep, ':', len(polys), 'polys in', len(xs), 'unknowns', xs, 'tdeg', [f.total_degree() for f in polys], flush=True)
    if len(polys) == len(xs):
        print('   ', mv(sups, 'keep_' + '_'.join(keep)), flush=True)
