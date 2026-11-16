"""Xi-hat at a stellarator-symmetric point (k1 = P0 = P2 = T1 = 0, b11 = c21 = c03 = 0) and factorisation attempts."""
import time
from flint import fmpq
from xi_load import load
E, polys = load()
Xh = polys['Xihat']
sym = {'k1': 0, 'P0': 0, 'P2': 0, 'T1': 0, 'b11': 0, 'c21': 0, 'c03': 0}
Xs = Xh.subs({k: fmpq(v) for k, v in sym.items()})
Xs = E.red(Xs)
print('Xi-hat at symmetric point: terms', len(Xs))
print(Xs)
t0 = time.time()
try:
    print('factor:', Xs.factor())
except Exception as ex:
    print('factor failed', ex)
print('time %.1f' % (time.time() - t0))
