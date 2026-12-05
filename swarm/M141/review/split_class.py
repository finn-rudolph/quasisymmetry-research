"""M141 referee: split census survivors by orbit class (T constant or not, kappa constant or not) using the Hurwitz jets,
and write one JSON per class (for jac.py / level5.py). Also prints, per class, the value pattern of (k0^4, T0 + nu, ...)
that the T-constant points share, if any.
Usage: split_class.py p file.json outprefix
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lane'))
import field  # noqa: E402

p = int(sys.argv[1])
surv = json.load(open(sys.argv[2]))['survivors']
pre = sys.argv[3]
F = field.Field(p)
N = 30
cls = {}
for c0 in range(0, len(surv), 500):
    ch = surv[c0:c0 + 500]
    b = np.array([[s[k] for k in ['k0', 'P1', 'T0']] for s in ch], dtype=np.int64)
    C = {k: np.array([s[k] for s in ch], dtype=np.int64) for k in field.CONST}
    xi, K, PP, TT = F.run(b[:, 0], b[:, 1], b[:, 2], C, N)
    for j, s in enumerate(ch):
        tc = bool((TT[1:N + 1, j] % p == 0).all())
        kc = bool((K[1:N + 1, j] % p == 0).all())
        cls.setdefault((kc, tc), []).append(s)
for (kc, tc), lst in sorted(cls.items()):
    name = '%s_k%s_T%s.json' % (pre, 'const' if kc else 'var', 'const' if tc else 'var')
    Path(name).write_text(json.dumps({'p': p, 'survivors': lst}))
    print('kappa const %s, T const %s: %d points -> %s' % (kc, tc, len(lst), name))
    inv = lambda a: pow(int(a) % p, -1, p)
    pat = Counter()
    for s in lst:
        k4 = pow(s['k0'], 4, p)
        C_ = (s['nu'] ** 2 - s['nu'] ** 2 * inv(k4) + 2 * s['T0'] * s['nu'] * inv(s['k0'] ** 2)) % p
        pat[('nu^2 k0^2', s['nu'] ** 2 * s['k0'] ** 2 % p, 'T0/(nu k0^2)', s['T0'] * inv(s['nu'] * s['k0'] ** 2) % p)] += 1
    print('   most common (k0^4, T0/nu):', pat.most_common(8))
