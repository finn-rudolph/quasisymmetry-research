"""M141: Hurwitz check of given points (survivors JSON) mod p: Xi-hat jets to order N, kappa and T constant?
Usage: orbit_check.py p N file.json"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import field
p, N = int(sys.argv[1]), int(sys.argv[2])
S = json.load(open(sys.argv[3]))['survivors']
F = field.Field(p)
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
arr = np.array([[s[k] for k in keys] for s in S], dtype=np.int64)
xi, K, PP, TT = F.run(arr[:, 0], arr[:, 1], arr[:, 2], {k: arr[:, keys.index(k)] for k in field.CONST}, N)
for j in range(len(S)):
    print('point %d: Xi-hat jets 0..%d zero: %s; kappa const: %s; T const: %s; P1 = %d' % (
        j, N, bool((xi[:, j] == 0).all()), bool((K[1:N + 1, j] == 0).all()), bool((TT[1:N + 1, j] == 0).all()),
        int(PP[1, j])))
