"""Coordinate change s-gauge (p, b, s) -> e-chart (p, b, e): an s-gauge stage-N solution with e_s(0) != 0 gives
an e-chart stage-(N-1) jet.  Steps: E(p,b,s) = |grad p|^2 (series), rescale x -> sqrt(e0) x so that e(0) = 1
(C, D, beta scale by k = 1/sqrt(e0)), invert E(p,b,sigma) = e0 (1 + eps) for sigma(p,b,eps), compose
X'(p,b,eps) = sqrt(e0) X(p,b,sigma), rotate (X'_e(0) || z, X'_b(0) in the yz-plane); residual in the free e-chart.
Usage: s2e.py N file.npy out.npy [es=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer

N, f, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
Ss = make_chart(N, gauge='s', sfix=True, es=es)
y = np.load(f)
A = Ss.A
d = Ss.parts(jnp.asarray(y))
E = np.asarray(Ss.e_series(d))
X = [np.asarray(v) for v in Ss.unpack(jnp.asarray(y))[0]]
beta, C, D = (np.asarray(v) for v in Ss.unpack(jnp.asarray(y))[1:])
mono = A.monos
s0 = (mono[:, 2] == 0).astype(float)
mul = lambda a, b: np.asarray(A.mul(jnp.asarray(a), jnp.asarray(b)))
dd = lambda a, ax: np.asarray(A.d(jnp.asarray(a), ax))
inv = lambda a: np.asarray(A.inv(jnp.asarray(a)))


def compose3(Xs, sig):
    """Xs(p, b, sigma(p, b, eps)) with sigma(0) = 0; third variable of the result = eps."""
    out = np.zeros(A.n)
    term = np.array(Xs)
    pw = np.zeros(A.n); pw[0] = 1.0
    fact = 1.0
    for k in range(A.N + 1):
        if k > 0:
            term = dd(term, 2)
            pw = mul(pw, sig)
            fact *= k
        out = out + mul(term * s0, pw) / fact
    return out


e0 = E[0]
eps = np.zeros(A.n); eps[A.index[(0, 0, 1)]] = 1.0
target = e0 * (np.eye(1, A.n, 0)[0] + eps)
sig = eps * e0 / dd(E, 2)[0]
Es = dd(E, 2)
for it in range(int(np.ceil(np.log2(N + 1))) + 4):
    r = compose3(E, sig) - target
    sig = sig - mul(r, inv(compose3(Es, sig)))
print(f"inversion residual (degree <= N-2): {np.max(np.abs((compose3(E, sig) - target)[A.deg <= N - 2])):.1e}; e0={e0:.6f}")
k = 1.0 / np.sqrt(e0)
Xn = [compose3(X[c], sig) / k for c in range(3)]
# rotation gauge: X_e(0) along z, X_b(0) in the yz-plane
Xe0 = np.array([dd(Xn[c], 2)[0] for c in range(3)]); Xb0 = np.array([dd(Xn[c], 1)[0] for c in range(3)])
ez = Xe0 / np.linalg.norm(Xe0)
ey = Xb0 - (Xb0 @ ez) * ez; ey /= np.linalg.norm(ey)
ex = np.cross(ey, ez)
R = np.array([ex, ey, ez])
Xr = [sum(R[i, c] * Xn[c] for c in range(3)) for i in range(3)]
if np.linalg.det(R) < 0:
    print("warning: reflection")
Se = make_chart(N - 1, gauge='e', free=True)
ye = np.zeros(Se.ny)
o = Se.off
for c in range(3):
    ye[o[c]:o[c + 1]] = [Xr[c][A.index[tuple(Se.A.monos[i])]] for i in Se.xfree[c]]
ye[o[3]:o[4]] = [k * beta[A.index[tuple(Se.A.monos[i])]] for i in Se.bfree]
ye[o[4]:o[5]] = [k * C[A.index[tuple(Se.A.monos[i])]] for i in Se.cfree]
ye[o[5]:o[6]] = [k * D[A.index[tuple(Se.A.monos[i])]] for i in Se.pfree]
F = np.asarray(Se.F(jnp.asarray(ye)))
de = Se.parts(jnp.asarray(ye))
print(f"e-chart N={N-1}: |F| = {np.linalg.norm(F):.2e}; C0' = {float(de['C'][0]):.4f}, |X_e(0)| = {np.linalg.norm(Xe0):.4f}, "
      f"mu0 = {float(de['mu'][0]):.4f}, beta0 = {float(de['beta'][0]):.4f}, D0 = {float(de['D'][0]):.4f}")
np.save(out, ye)
