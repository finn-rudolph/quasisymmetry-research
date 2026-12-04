"""M141: random Killing points (fixed points of X with pressure) mod p as a survivors JSON (controls for level5.py).
P1 = 0, T0 = nu (1/k0^2 - k0^2)/2; pp from T2 = 0 (affine in pp); c30, j2 from Cb = Xh = 0 (affine) at random c12, I4.
Usage: killing_pts.py p n out.json
"""
import json
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import field  # noqa: E402

p, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
F = field.Field(p)
rng = random.Random(41)
pts = []


def at(pt, N=0):
    C = {k: np.array([pt[k]], dtype=np.int64) for k in field.CONST}
    return F.run(np.array([pt['k0']]), np.array([pt['P1']]), np.array([pt['T0']]), C, N)


while len(pts) < n:
    k0 = rng.randrange(1, p)
    nu = rng.randrange(1, p)
    T0 = nu * (pow(k0 * k0, -1, p) - k0 * k0) * pow(2, -1, p) % p
    if T0 == 0:
        continue
    pt = {'k0': k0, 'P1': 0, 'T0': T0, 'nu': nu, 'b20': rng.randrange(p), 'b02': rng.randrange(p),
          'I2': rng.randrange(p), 'pp': 0, 'c30': 0, 'c12': rng.randrange(p), 'j2': 0, 'I4': rng.randrange(p)}
    t0 = int(at(pt)[3][2, 0])
    pt['pp'] = 1
    t1 = int(at(pt)[3][2, 0])
    if (t1 - t0) % p == 0:
        continue
    pt['pp'] = (-t0) * pow(t1 - t0, -1, p) % p
    vals = {}
    for c30, j2 in ((0, 0), (1, 0), (0, 1)):
        pt['c30'], pt['j2'] = c30, j2
        xi, K, PP, TT = at(pt)
        vals[(c30, j2)] = (int(PP[3, 0]), int(xi[0, 0]))
    f0 = vals[(0, 0)]
    a = [(vals[(1, 0)][i] - f0[i]) % p for i in range(2)]
    b = [(vals[(0, 1)][i] - f0[i]) % p for i in range(2)]
    det = (a[0] * b[1] - a[1] * b[0]) % p
    if det == 0:
        continue
    di = pow(det, -1, p)
    pt['c30'] = (-f0[0] * b[1] + f0[1] * b[0]) * di % p
    pt['j2'] = (-a[0] * f0[1] + a[1] * f0[0]) * di % p
    xi, K, PP, TT = at(pt, 12)
    assert (xi == 0).all() and K[2, 0] == 0 and TT[2, 0] == 0 and PP[3, 0] == 0
    pts.append(pt)
Path(out).write_text(json.dumps({'survivors': pts}))
print(len(pts), 'Killing points; Xi-hat jets to order 12 vanish at all')
