"""M19: projector-free Cartesian stage-11 objective at a chart stage-10 jet (float64).

obj_C(X) = min over the Cartesian stage-10 fiber over the 6-jet of X of |[Phi]_7|  (Lemma 1: stage 11 <=> [Phi]_7 = 0).
Stage 10 is affine in levels 7..10 given the 6-jet (weights), and [Phi]_7 is affine in levels >= 7, so this is an exact
linear least-squares problem: solve the syzygy-free rows of levels 7..10 (M y + h = 0; at a point of Z_10 this is
consistent), fiber = y_part + null(M) z, then minimise |phi0 + P y| over z.
Coordinates: the physical similarity x' = k x (B_m -> B_m / k^|m|, p_m -> p_m / k^|m|, c, d -> c/k, d/k) with
k = coefficient growth, then |[Phi]_7| is reported for the rescaled jet (dimensionless: B0 has |B0| = 1).
usage: cfiber.py file N_chart [unit=11 rho=0.3 | free=0/1] [k=auto]"""
import sys
import numpy as np
from convert import chart_to_cart, to_cart, load, make_chart
from cart import Cart

f, Nch = sys.argv[1], int(sys.argv[2])
kw = dict(a.split('=') for a in sys.argv[3:] if '=' in a)
if 'unit' in kw:
    from m2lib import sfix_chart
    Sc = sfix_chart(int(kw['unit']), rho=float(kw.get('rho', 0.3)), fix_Xe=float(kw.get('rho', 0.3)), fix_C=None,
                    fix_es=None)
else:
    Sc = make_chart(Nch, gauge='s', free=kw.get('free', '0') == '1', sfix=True, es=None)
y = np.array([float(v) for v in open(f).read().split()]) if f.endswith('.txt') else load(f)
N, K0 = 10, 6
q, Bx, ux, cv, dv, A, chk = chart_to_cart(Sc, y, N)
S = Cart(N, p=None)
X = to_cart(S, A, q, Bx, cv, dv)
R = S.R
# growth and similarity scaling
def maxdeg(X, d):
    v = [abs(X[i]) for i, c in enumerate(S.cols) if c[0] in ('p', 'B') and R.deg[c[3]] == d]
    return max(v) if v else 0.0
g = (maxdeg(X, 10) / max(maxdeg(X, 4), 1e-300)) ** (1 / 6)
k = float(kw['k']) if 'k' in kw and kw['k'] != 'auto' else max(1.0, g)
Xs = X.copy()
for i, c in enumerate(S.cols):
    if c[0] in ('p', 'B'):
        Xs[i] = X[i] / k ** R.deg[c[3]]
    else:
        Xs[i] = X[i] / k
X = Xs
res = S.residual(X)
print(f"{f}: inversion {chk:.1e}; growth {g:.2f}, similarity k={k:.2f}; max|row| level<=10 after scaling "
      f"{np.max(np.abs(res[S.rowlev <= 10])):.2e}; max|coef| {np.max(np.abs(X)):.2e}", flush=True)
keep = np.ones(S.neq, bool)
for i, r in enumerate(S.rows):
    if r[0] == 'E1' and r[2] == 2 and R.mons[r[3]][2] >= 1:
        keep[i] = False
rH = np.nonzero(keep & (S.rowlev > K0) & (S.rowlev <= N))[0]
iH = np.nonzero(S.collev > K0)[0]
Y0 = X.copy()
Y0[iH] = 0.0
h = S.residual(Y0)[rH]
ph0 = S.deg_part(S.phi(Y0), 7)
M = np.zeros((len(rH), len(iH)))
Pm = np.zeros((len(ph0), len(iH)))
for j, c in enumerate(iH):
    Y = Y0.copy()
    Y[c] = 1.0
    M[:, j] = S.residual(Y)[rH] - h
    Pm[:, j] = S.deg_part(S.phi(Y), 7) - ph0
U, s, Vt = np.linalg.svd(M)
tol = s[0] * 1e-10
r = int((s > tol).sum())
print(f"fiber matrix {M.shape}: rank {r} (sv at rank: {s[r - 1]:.2e} | {s[r] if r < len(s) else 0:.2e}), "
      f"fiber dim {M.shape[1] - r}", flush=True)
ypart = -Vt[:r].T @ ((U[:, :r].T @ h) / s[:r])
cons = np.linalg.norm(M @ ypart + h)
print(f"stage-10 consistency over the 6-jet: |M y + h| = {cons:.2e} (|h| = {np.linalg.norm(h):.2e})", flush=True)
Nf = Vt[r:].T
phi_part = ph0 + Pm @ ypart
phi_chart = S.deg_part(S.phi(X), 7)
G = Pm @ Nf
sg = np.linalg.svd(G, compute_uv=False)
z, *_ = np.linalg.lstsq(G, -phi_part, rcond=1e-12)
phi_min = phi_part + G @ z
print(f"|[Phi]_7| at the chart's representative {np.linalg.norm(phi_chart):.3e}; at the min-norm fiber point "
      f"{np.linalg.norm(phi_part):.3e}; MIN over the fiber {np.linalg.norm(phi_min):.3e}", flush=True)
print("coupling P.null(M) singular values (rank = absorbed conditions): " +
      " ".join(f"{v:.1e}" for v in sg[:20]), flush=True)
