"""Hidden conditions: top harmonic components of Delta^k T and Delta^k D; which chi-jet weights occur."""
import sys, time
from linesys import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
t0 = time.time()
S = build(N)
R = S['R']; cw = chi_weight(R)
for nm in ('Th', 'Dn'):
    ser = S[nm]; k = 0
    while ser.N >= 1:
        for p in range(1, ser.N + 1, 2):
            f = ser.get(p, 0)
            top, vs = top_stage(R, f, cw)
            print('%s: (Delta^%d)_{%d,0}: terms %d, dil.weight %s, nominal stage %d, actual top stage %d, top vars %s'
                  % (nm, k, p, len(f), sorted(R.wdeg(f)), p + 4 + 2*k, top, vs), flush=True)
        ser = lap(ser); k += 1
print('time', time.time() - t0)
