"""Stage-11 elimination at a stage-10 point: singular values of M around the numerical rank and the projected
residual |P_perp,k h| as a function of the rank cut k (does the obstruction live in the true cokernel or in tiny
singular directions that huge high-level coefficients could absorb?).  usage: f11_rankcut.py file.npy [N=11] [K0=6]"""
import sys, os, numpy as np, jax.numpy as jnp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
from m2lib import make_chart, transfer, Elim
f = sys.argv[1]
kw = dict(a.split('=') for a in sys.argv[2:] if '=' in a)
N, K0 = int(kw.get('N', 11)), int(kw.get('K0', 6))
z = np.load(f, allow_pickle=True)
if z.dtype.kind in 'US':
    z = np.array([float(v) for v in z])
S10 = make_chart(10, gauge='s', free=False, sfix=True, es=1.0)
S = make_chart(N, gauge='s', free=False, sfix=True, es=1.0); S.chunk = 32
E = Elim(S, K0, noid=True)
yL, _ = E.split(transfer(S10, z, S))
M, h = E.Mh(yL)
U, sv, Vt = np.linalg.svd(M, full_matrices=True)
c = U.T @ h
nr, ncol = M.shape
print(f"stage {N}, K0={K0}: M {M.shape}, sv[0]={sv[0]:.2e}; |h|={np.linalg.norm(h):.2e}")
r10 = int(np.sum(sv > 1e-10 * sv[0]))
print(f"rank at 1e-10 cut: {r10} -> conditions {nr - r10}")
for k in range(max(r10 - 6, 0), min(len(sv), r10 + 12)):
    res = np.linalg.norm(c[k:])           # projection of h on span(U[:, k:]) = residual with rank k
    print(f"  k={k}: sv[k-1]/sv0={sv[k-1]/sv[0]:.2e}  residual with rank k: {res:.3e}  conditions {nr - k}  "
          f"|w| needed for direction k-1: {abs(c[k-1])/sv[k-1]:.1e}")
