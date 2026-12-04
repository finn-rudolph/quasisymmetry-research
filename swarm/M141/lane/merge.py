"""M141: merge the slice JSONs of census.py for one prime; classify the non-Killing survivors of all orders.
Usage: merge.py p DIR   (reads DIR/*.json except merged.json; writes DIR/merged.json)
Classification of each survivor: X31 (x31.member), and the orbit shape from Hurwitz jets to order 20 (kappa constant,
T constant, P identically zero).
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

p = int(sys.argv[1])
D = Path(sys.argv[2])
files = sorted(f for f in D.glob('*.json') if f.name != 'merged.json')
stage1 = Counter()
alive = Counter()
kexp = kfound = 0
kok = True
surv = []
K = None
for f in files:
    d = json.loads(f.read_text())
    K = d['K']
    for k, v in d['stage1'].items():
        stage1[k] += v
    for k, v in d.get('alive_after', {}).items():
        alive[k] += v
    kexp += d['killing_expected']
    kfound += d['killing_found']
    kok &= d['killing_expected'] == d['killing_found']
    surv += d['survivors']
print('p %d: %d slice files; grid points %d; stage-1 survivors (N_0..N_8) %d' % (
    p, len(files), stage1['grid'], stage1.get('surv_N8', 0)))
print('positive control: Killing points expected %d, found %d, equal in every slice: %s' % (kexp, kfound, kok))
print('non-Killing alive after N_k: %s' % dict(sorted(alive.items(), key=lambda t: int(t[0][1:]))))
print('non-Killing survivors of all orders <= %s: %d' % (K, len(surv)))
cls = Counter()
rows = []
if surv:
    import field
    import x31
    F = field.Field(p)
    keys = ('k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4')
    N = 20
    for s in range(0, len(surv), 500):
        ch = surv[s:s + 500]
        arr = {k: np.array([x[k] for x in ch], dtype=np.int64) for k in keys}
        xi, Kj, PP, TT = F.run(arr['k0'], arr['P1'], arr['T0'], {k: arr[k] for k in field.CONST}, N)
        for i, x in enumerate(ch):
            tag = ('X31' if x31.member(x, p) else 'notX31',
                   'kappa-const' if (Kj[1:N + 1, i] == 0).all() else 'kappa-var',
                   'T-const' if (TT[1:N + 1, i] == 0).all() else 'T-var',
                   'P=0' if (PP[:N + 1, i] == 0).all() else 'P-var')
            cls[tag] += 1
            rows.append({'pt': x, 'class': tag})
    for k, v in sorted(cls.items(), key=lambda t: -t[1]):
        print('  %6d  %s' % (v, ' '.join(k)))
    nx = x31.enumerate_points(p)
    print('X31 family points on the census domain (direct enumeration): %d; found among the survivors: %d' % (
        len(nx), sum(1 for r in rows if r['class'][0] == 'X31')))
(D / 'merged.json').write_text(json.dumps({'p': p, 'K': K, 'stage1': stage1, 'alive_after': alive,
                                           'killing_expected': kexp, 'killing_found': kfound, 'killing_ok': kok,
                                           'n_survivors': len(surv), 'classes': {' '.join(k): v for k, v in cls.items()},
                                           'survivors': rows}, indent=0))
