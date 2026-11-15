"""Generation dimensions at X7's W = 0 germ (seed of x7_tangent.py): surviving level-n kernel dims after 1, 2, 3
generations (linearised at the 3-jet), and the first-generation transfer rank.  usage: x7_gens.py [dd]"""
import sys, os
import numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'x7_tangent.py')).read().split("S3 = Stage(3, p)")[0]
sys.argv = [sys.argv[0], '6'] + sys.argv[1:2]
exec(src)
S3, X3 = seed(3)
bd = base_data(S3, X3)
print('dd =', dd, ' W0', bd['W0'], 'G0', bd['G0'], 'S0 nonzero', bool(np.any(bd['S0'])))
for n in (5, 6, 7, 8):
    out = []
    for g in (1, 2, 3):
        S = Stage(n + g, p)
        d_, tot = gen_kernel_dims(S, lift(S3, X3, S), n, g)
        out.append(d_)
    print('  n', n, 'surviving level-n dims after 1, 2, 3 generations:', out, flush=True)
