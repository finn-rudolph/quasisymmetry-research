"""M56 t6: M40's Model.validate (against M16's residual and Jacobian at random points, mod p) for the build with
(h, g, s) symbolic, as used for the Q-model."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40'))
from m40_engine import Model
for p in (32003, 67108859):
    M = Model(p, 9, verbose=False)
    B = M.build(0, 0, 0, params={'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}, verbose=False)
    print('p = %d:' % p, [M.validate(B, seed=sd, verbose=False) for sd in (1, 2, 3)], flush=True)
