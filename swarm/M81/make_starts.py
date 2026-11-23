"""M81: the start file for arcs.py: every certified real E_T point of points.py's output whose stage-10 exclusion is
certified, with M79's float64 kernel-form point X (11 coordinates at h = 1, from the union) and the CORE10 point (25
digits).  usage: make_starts.py UNION.npy POINTS.jsonl [POINTS_HP.jsonl ...] OUT.json"""
import sys, json
import numpy as np
U = np.load(sys.argv[1], mmap_mode='r')
recs = {}
for f in sys.argv[2:-1]:
    for l in open(f):
        r = json.loads(l)
        if r.get('excluded'):
            recs[r['index']] = r
out = []
for i in sorted(recs):
    r = recs[i]
    X = np.array(U[i]).real
    out.append(dict(index=i, dell=r['dell'], X=[repr(float(v)) for v in X], x25=r['x25'], signs=r['signs']))
json.dump(out, open(sys.argv[-1], 'w'), indent=0)
print('%d start points (%d in D_ell) -> %s' % (len(out), sum(1 for r in out if r['dell'] == '+'), sys.argv[-1]))
