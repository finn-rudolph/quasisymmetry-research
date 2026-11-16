import sys, time
from tower import *
L = int(sys.argv[1])
t0 = time.time()
R, S, gens = generators(L, verbose=True)
for g in gens:
    print(g['name'], 'stage', g['stage'], 'terms', len(g['f']))
print('L', L, 'vars', len(R.names), 'time', time.time() - t0)
