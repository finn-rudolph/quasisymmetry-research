"""M38 cluster/make_plants.py: choose the planted points of the calibration job CAL from local search chunks and write
them to swarm/M38/cluster/plants.json (committed; *.npz is git-ignored).
A plant = a CONVERGED interior local minimum p* of the walled stage-10 objective of run A3 / A6 (the objective of the
cluster job MS10a): kernel coordinates P (84 numbers) in the chart `aref` (0 = structural chart), its 5-jet X5 (160
coefficients, chart-independent) and invariants.  20 plants: quantiles of f among the admissible minima, alternating
between structural-chart minima (a < 1.2; these can also carry a planted 3-plane) and others.
Usage (repository root): .venv/bin/python swarm/M38/cluster/make_plants.py swarm/M38/runs/A3_w*.npz swarm/M38/runs/A6_w*.npz
"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import gen  # noqa
import numpy as np
import cover

files = [f for f in sys.argv[1:] if f.endswith('.npz')]
rows = []
for fn in files:
    d = np.load(fn, allow_pickle=True)
    for i in range(len(d['f'])):
        if str(d['status'][i]) != 'locmin' or not np.isfinite(d['f'][i]):
            continue
        a = abs(d['a'][i]); H = float(d['H'][i]); W0 = float(np.real(d['W0'][i])); G0 = float(np.real(d['G0'][i]))
        if not (0.2 < a < 3.5 and float(d['sigma'][i]) > 0.15 and float(d['pmax'][i]) < 1e6 and abs(W0) / H ** 3 > 0.02 and abs(G0) / H > 0.1
                and float(d['grel'][i]) < 1e-6):
            continue
        rows.append(dict(src='%s#%d' % (os.path.basename(fn), i), f=float(d['f'][i]), a=float(a), G0=G0, W0=W0, H=H, sigma=float(d['sigma'][i]),
                         aref=float(d['aref'][i]), P=[float(v) for v in np.real(d['P'][i])], X5=[float(v) for v in np.real(d['X5'][i])]))
rows.sort(key=lambda r: r['f'])
struct = [r for r in rows if r['aref'] == 0.0]
other = [r for r in rows if r['aref'] != 0.0]
print('%d admissible converged minima (%d in the structural chart)' % (len(rows), len(struct)))


def pick(lst, k):
    idx = np.unique(np.round(np.linspace(0.05, 0.95, k) * (len(lst) - 1)).astype(int))
    return [lst[i] for i in idx]


plants = pick(struct, 8) + pick(other, 12)
# no two plants in the same Z2 x Z2 orbit
Z = cover.normalise(cover.canonical(np.array([p['X5'] for p in plants])))
keep = []
for i in range(len(plants)):
    if all(np.linalg.norm(Z[i].astype(float) - Z[j].astype(float)) > 1e-3 for j in keep):
        keep.append(i)
plants = [plants[i] for i in keep]
plants.sort(key=lambda r: (r['aref'] != 0.0, r['f']))          # structural-chart plants first (indices 0..7)
json.dump(dict(note='M38 calibration plants: interior local minima of the walled stage-10 objective (beta .75, gamma .25, sig .1, amax 4); '
                    'P = kernel coordinates in the chart aref (0 = structural), X5 = 5-jet; plants with aref = 0 come first',
               plants=plants), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plants.json'), 'w'))
for k, p in enumerate(plants):
    print('plant %2d: %-22s f %.2e a %.3f G0 %+.3f W0 %+.3g |H| %.2f sigma %.2f aref %.3f' % (k, p['src'], p['f'], p['a'], p['G0'], p['W0'], p['H'], p['sigma'], p['aref']))
