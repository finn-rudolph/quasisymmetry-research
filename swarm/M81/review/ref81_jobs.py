"""Referee of M81: the sample for ref81_check.py.  From M81's 1127 certified real points over h = 1 (the E_T-certified
records of swarm/M81/scratch/points.jsonl, with the 1000-bit redo points_hp.jsonl): 22 random points in D_ell and 8
outside (numpy default_rng(SEED)), plus edge cases given by index.  X = M79's stored point (union_final.npy, real part),
the start of the E_T certificate; M81's x25 and signs are attached for the comparison only.
usage: ref81_jobs.py SEED OUT.json [EDGE,EDGE,...]"""
import sys, json
import numpy as np
seed, outp = int(sys.argv[1]), sys.argv[2]
edge = [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else []
R = {}
for f in ('swarm/M81/scratch/points.jsonl', 'swarm/M81/scratch/points_hp.jsonl'):
    for l in open(f):
        r = json.loads(l)
        R[r['index']] = r
ok = sorted(i for i, r in R.items() if r.get('et_pass'))
dell = [i for i in ok if R[i]['dell'] == '+']
out_ = [i for i in ok if R[i]['dell'] == '-']
rng = np.random.default_rng(seed)
pick = sorted(rng.choice(dell, 22, replace=False).tolist()) + sorted(rng.choice(out_, 8, replace=False).tolist())
pick += [i for i in edge if i not in pick]
U = np.load('swarm/M79/scratch/union_final.npy', mmap_mode='r')
jobs = [dict(tag='u%d' % i, index=i, X=[float(v) for v in np.array(U[i]).real], h=1.0,
             m81=dict(x25=R[i].get('x25'), signs=R[i].get('signs'), dell=R[i]['dell'])) for i in pick]
json.dump(jobs, open(outp, 'w'))
print('%d certified (%d D_ell); sample seed %d: %d jobs: %s' % (len(ok), len(dell), seed, len(jobs), [j['index'] for j in jobs]))
