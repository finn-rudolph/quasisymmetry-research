"""usage (from the repository root): python swarm/M79/prior/start.py TMP   (TMP holds M70's evencore_q.pkl, Ncore_q.pkl:
   M70_TMP=TMP for swarm/M70/qmodel.py 15 4, oddcore_q.py, evencore_q.py, evencore_q.py --compose; about 2 min).
Start point: M65's certified real E_T jet at h = 1 (swarm/M65/runs/etcert_ET1_k22.json) mapped to M70's kernel
form; float64 Newton polish; residual relative to the term scale; Jacobian conditioning."""
import sys, os, json, time
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from etsys import ETSystem, XN

TMP = sys.argv[1]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d = json.load(open(os.path.join(ROOT, 'swarm/M65/runs/etcert_ET1_k22.json')))
z = [float(Fraction(x)) for x in d['z']]
# y = z[:28] in QM.U order: names indices [0..23, 25, 27, 29, 30]; e3_1 = 1, e3_2 = 2, e3_3 = 3, e4_2 = 6, e4_4 = 8
U = list(range(24)) + [25, 27, 29, 30]
names = ['e3_0', 'e3_1', 'e3_2', 'e3_3', 'e4_0', 'e4_1', 'e4_2', 'e4_3', 'e4_4']
y = {n: z[U.index(i)] for i, n in enumerate(names) if i in U}
g, s = z[54], z[55]
t0 = time.time()
S = ETSystem(TMP)
print('system: %d base polynomials, %d terms, %d jet monomials, %d parameter monomials (%.1fs)' % (
    S.npoly, S.nterms, S.nJ, S.nP, time.time() - t0))
e = np.array([y['e3_1'], y['e3_2'], y['e3_3'], y['e4_2'], y['e4_4']], dtype=complex)
h = 1.0
b = S.base(e, h, g, s)
val = b['val']
vP = -2 * e[2]; vu = 2 * e[2] + g * s
A = np.array([[val[5 + 6 * i + j] for j in range(4)] for i in range(6)])
rhs = -np.array([vP * val[5 + 6 * i + 4] + vu * val[5 + 6 * i + 5] for i in range(6)])
w, res, rk, sv = np.linalg.lstsq(A, rhs, rcond=None)
print('N[:, :4] singular values', sv, 'lstsq residual', res)
X = np.concatenate([e, w, [g, s]]).astype(complex)
for it in range(8):
    F, JX, Fh, sc = S.F(X, h, need_abs=True)
    rel = np.abs(F) / sc
    dX = np.linalg.solve(JX, -F)
    print('it %d: max |F_i|/scale_i %.2e, |dX|/|X| %.2e, cond(JX) %.2e' % (
        it, rel.max(), np.abs(dX).max() / np.abs(X).max(), np.linalg.cond(JX)))
    X = X + dX
print('polished point:', dict(zip(XN, np.round(X.real, 12))))
print('max |imag| %.1e' % np.abs(X.imag).max())
print('certified g, s:', d['gf'], d['sf'], ' polished:', X[9].real, X[10].real)
np.save(os.path.join(TMP, 'start_ET1.npy'), X)
t0 = time.time()
for _ in range(20):
    S.F(X, h)
print('time per F+J evaluation: %.2f ms' % ((time.time() - t0) / 20 * 1000))
