"""E2: tangent space of Z_9 at X3's certified centre (float64): projections by level, and the level-3 directions
with frozen 2-jet: do they live in chi_3 (A/B parts) or in u_2 (stream part = transverse derivatives of the strain)?"""
import numpy as np
from lib21 import *

X = load_x3_center()
S9 = Stage(9)
R = S9.R
J = S9.jacobian(X)
U_, sv, Vt = np.linalg.svd(J)
print('sing values around rank:', sv[555:566])
rk = int((sv > 1e-9 * sv[0]).sum())
N = Vt[rk:].T                      # kernel basis, 594 x 33
print('rank', rk, 'kernel', N.shape[1])
lev = S9.collev
for K in range(1, 10):
    s = np.linalg.svd(N[lev <= K], compute_uv=False)
    print('proj levels<=%d: dim' % K, int((s > 1e-7).sum()), ' smallest kept/first dropped', s[(s > 1e-7)].min(), (s[s <= 1e-7].max() if (s <= 1e-7).any() else None))
# kernel vectors with zero variation at levels <= 2
A = N[lev <= 2]
u2, s2, v2t = np.linalg.svd(A)
r2 = int((s2 > 1e-7).sum())
N2 = N @ v2t[r2:].T                # frozen 2-jet tangent vectors (33 - 12 = 21)
print('frozen 2-jet tangent dim', N2.shape[1])
A3 = N2[lev == 3]
u3, s3, v3t = np.linalg.svd(A3, full_matrices=False)
print('level-3 singular values of frozen-2-jet tangent:', s3[:5])
D3 = u3[:, :2]                      # two level-3 directions (in level-3 column coordinates)
cols3 = [c for c in S9.cols if c[1] == 3]
is_chi = np.array([c[0] == 'chi' for c in cols3])
for k in range(2):
    print('dir', k, ' |chi_3 part|', np.linalg.norm(D3[is_chi, k]), ' |u_2 part|', np.linalg.norm(D3[~is_chi, k]))
# in each of the two directions: variation of grad S (0) and of chi_3
def unpack3(vec3):
    Xv = np.zeros(S9.nunk); Xv[lev == 3] = vec3
    return S9.fields(Xv)
chi0, u0s = S9.fields(X)
B0 = np.array([R.d(chi0, k)[0] for k in range(3)])
uu0 = np.array([u0s[k][0] for k in range(3)])
for k in range(2):
    dchi, du = unpack3(D3[:, k])
    Sm, Am = strain(R, du)
    gS = np.array([[[R.d(Sm[i][j], l)[0] for l in range(3)] for j in range(3)] for i in range(3)])  # d_l S_ij
    print('dir', k, '|grad S|', np.linalg.norm(gS), ' |B0.grad S|', np.linalg.norm(gS @ B0), ' |u0.grad S|', np.linalg.norm(gS @ uu0))
    divS = np.einsum('ijj->i', gS)
    print('     |div S|', np.linalg.norm(divS))
