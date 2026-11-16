import sys, time
from linesys import *
N = int(sys.argv[1])
t0 = time.time()
S = build(N, verbose=True)
R = S['R']
for nm in ('Th', 'Dn'):
    ser = S[nm]
    for k in sorted(ser.c):
        if k[0] >= k[1] and k[0] + k[1] == N - 4:
            print(nm, k, 'terms', len(ser.c[k]), 'weights', sorted(R.wdeg(ser.c[k])))
print('nvars', len(R.names), 'time', time.time() - t0)
