"""Controls for series_engine: level-4 rows, the seven level-5 rows at (M, L), reality, U(1) invariance."""
import time
import numpy as np
import series_engine as se

rng = np.random.default_rng(1)
B = 6
z = rng.normal(size=(B, 14))
z[:, 7] = -np.abs(z[:, 7])
x0, consts = se.real_state(z)
t0 = time.time()
out = se.phi_series(x0, consts, J=3, checks=True)
print('time', round(time.time() - t0, 2), 's for B =', B)
for k, v in out['checks'].items():
    print(k, np.array2string(v, precision=2))
print('w0', out['w0'])
print('Xi imag/real', np.abs(out['Xi'].imag).max(), np.abs(out['Xi'].real).max())
print('L imag/real', np.abs(out['L'].imag).max(), np.abs(out['L'].real).max())
print('M imag/real', np.abs(out['M'].imag).max(), np.abs(out['M'].real).max())
print('detA0', out['detA0'])
# U(1): rotate state
th = 0.7
w = np.exp(1j * th * np.array([1, -1, 1, -1, 2, -2, 2, -2, 0]))
out2 = se.phi_series(x0 * w, consts, J=3)
for key in ('Xi', 'L', 'M', 'k'):
    print('U(1)', key, np.abs(out2[key] - out[key]).max() / np.abs(out[key]).max())
# complex (non-real) point too
xc = x0 + 0.3 * (rng.normal(size=x0.shape) + 1j * rng.normal(size=x0.shape))
cc = consts + 0.2j * rng.normal(size=consts.shape)
o3 = se.phi_series(xc, cc, J=2, checks=True)
for k, v in o3['checks'].items():
    print('complex', k, np.array2string(v, precision=2))
