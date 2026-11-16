"""Level 3 raw data: build with Nchi = 7, save Th and Dn components."""
import sys, time, pickle
from linesys import *
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
S = build(N, verbose=True)
R = S['R']
out = {'names': R.names, 'weight': R.weight}
for nm in ('Th', 'Dn', 'Om', 'V', 'J', 'F', 'G', 'H'):
    ser = S[nm]
    out[nm] = {k: v.to_dict() for k, v in ser.c.items()}
    if nm in ('Th', 'Dn'):
        for k in sorted(ser.c):
            print(nm, k, 'terms', len(ser.c[k]), 'weights', sorted(R.wdeg(ser.c[k])))
pickle.dump(out, open('swarm/M25/runs/raw_N%d.pkl' % N, 'wb'))
print('time', time.time() - t0)
