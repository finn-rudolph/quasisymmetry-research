"""M38 keypoints: the chunk files runs/*.npz are git-ignored, so the points behind the main statements are kept in
runs/key_points.json (committed).  `keypoints.py pack` writes the json from the local chunks; `keypoints.py unpack`
writes runs/key_points.npz in the format of search.py's chunks (fields status, f, P, aref, X5, grel, a, G0, W0, H, ...),
usable by ana_zero.py, refine10.py, mpref.py, t14_spec.py, cover.py:
    index 0..4   five of the six control zeros of run C3 (G0 = 0, M18 type; result.md item 7; the sixth was in a
                 chunk that was not written)
    index 5, 6   the two near misses examined in mixed precision (A3_w1_001 #15, A3_w0_003 #1; item 12)
    index 7      the interior minimum used for the scans and as planted point p* of P3 / P4 (A3_w1_001 #6)
Usage (repository root): .venv/bin/python swarm/M38/keypoints.py pack | unpack
"""
import sys, os, json, glob
import numpy as np
R = os.path.dirname(os.path.abspath(__file__))
KEYS = ('f', 'aref', 'grel', 'H', 'Q', 'sigma', 'pmax', 'it')
if sys.argv[1] == 'pack':
    pts = []
    for fn in sorted(glob.glob(os.path.join(R, 'runs', 'C3_w0_00*.npz'))):
        d = np.load(fn, allow_pickle=True)
        for i in np.nonzero(d['status'] == 'zero')[0]:
            pts.append((fn, int(i), 'control zero (G0 = 0)'))
    pts += [(os.path.join(R, 'runs', 'A3_w1_001.npz'), 15, 'near miss 1'), (os.path.join(R, 'runs', 'A3_w0_003.npz'), 1, 'near miss 2'),
            (os.path.join(R, 'runs', 'A3_w1_001.npz'), 6, 'interior minimum (scans, planted p*)')]
    out = []
    for fn, i, what in pts:
        d = np.load(fn, allow_pickle=True)
        e = dict(src='%s#%d' % (os.path.basename(fn), i), what=what, status=str(d['status'][i]),
                 P=[float(v) for v in np.real(d['P'][i])], X5=[float(v) for v in np.real(d['X5'][i])],
                 a=float(abs(d['a'][i])), G0=float(np.real(d['G0'][i])), W0=float(np.real(d['W0'][i])))
        for k in KEYS:
            e[k] = float(np.real(d[k][i])) if k in d.files else 0.0
        out.append(e)
    json.dump(out, open(os.path.join(R, 'runs', 'key_points.json'), 'w'))
    for j, e in enumerate(out):
        print('%d: %-22s %-36s f %.2e a %.4f G0 %+.3e W0 %+.4g' % (j, e['src'], e['what'], e['f'], e['a'], e['G0'], e['W0']))
else:
    out = json.load(open(os.path.join(R, 'runs', 'key_points.json')))
    np.savez_compressed(os.path.join(R, 'runs', 'key_points.npz'), status=np.array([e['status'] for e in out]),
                        P=np.array([e['P'] for e in out]), X5=np.array([e['X5'] for e in out]),
                        a=np.array([e['a'] for e in out]), G0=np.array([e['G0'] for e in out]), W0=np.array([e['W0'] for e in out]),
                        **{k: np.array([e[k] for e in out]) for k in KEYS})
    print('written runs/key_points.npz (%d points)' % len(out))
