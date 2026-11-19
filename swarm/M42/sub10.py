"""M42: 5-subsets of the 18 stage-10 polynomials at p0: MV (p0 supports, 0 added) vs vdim mod p (msolve)."""
import sys, os, subprocess, itertools, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from qslib import msolve
P = load_slice(os.path.join(RUNS, 'core_1_m2_3o2_L10.json'), stage=10)
which = sys.argv[1] if len(sys.argv) > 1 else 'all'
path = os.path.join(RUNS, 'sup10_p0.txt')
with open(path, 'w') as fh:
    fh.write('\n\n'.join('\n'.join(' '.join(map(str, e)) for e in sorted(set(q) | {(0,) * 5})) for q in P) + '\n')
args = ['julia', '--startup-file=no', os.path.join(HERE, 'jl', 'mvsub.jl'), path]
if which != 'all':
    args.append(which)
r = subprocess.run(args, capture_output=True, text=True, timeout=3600)
res = {}
for line in r.stdout.strip().split('\n'):
    a = line.split()
    if len(a) == 3:
        res[tuple(int(i) - 1 for i in a[0].split(','))] = int(a[1])
print(len(res), 'subsets; MV histogram (min..):', sorted(set(res.values()))[:10], r.stderr[-300:])
json.dump({','.join(map(str, k)): v for k, v in res.items()}, open(os.path.join(RUNS, 'mv10sub_p0.json'), 'w'))
best = sorted(res, key=lambda k: res[k])[:int(sys.argv[2]) if len(sys.argv) > 2 else 15]
q = 32003
for S in best:
    info = msolve.write_input(os.path.join(RUNS, 'sub10.ms'), [to_str(P[i], X, q) for i in S], q, variables=X)
    a = msolve.run_msolve(info.path, timeout=120, mode='g2', threads=2).answer
    vd = (a.vdim() if not a.is_unit else 0) if a.ok else None
    print('subset', S, 'MV', res[S], 'vdim mod %d' % q, vd, flush=True)
