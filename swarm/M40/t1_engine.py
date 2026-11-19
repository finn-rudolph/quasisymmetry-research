"""M40 t1: build the model at a slice (and on a line), validate, compare with M32's gx7 export if present."""
import sys, time, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
p = int(sys.argv[1]) if len(sys.argv) > 1 else 32003
M = Model(p, 9)
for hgs, params in [((1, 6, 0), None), ((1, 6, 1), None), ((0, 6, 0), {'tt': (1, 0, 0)})]:
    t0 = time.time()
    B = M.build(*hgs, params=params)
    print(hgs, params, 'inv: %d eqs, terms %s' % (len(B['inv']), [len(e[2]) for e in B['inv']]))
    print('   odd: %d rows; total terms %d; build %.1fs' % (len(B['odd']), sum(len(v) for e in B['odd'] for v in e[2].values()), time.time() - t0))
    assert M.validate(B)
    for k in ('u2_200', 'u1_200', 'u0_101'):
        print('   ', k, str(B['extras'][k])[:150])
