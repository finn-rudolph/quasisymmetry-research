"""M18: does the zero set of the stage-10 conditions near an invariant (stellarator-symmetric) stage-10 jet enter U?

At X9 = stage-9 truncation of an invariant stage-10 jet: T Z_9 (full system), split into invariant / anti-invariant
parts (the derivative is equivariant), and the derivative of Phi_6 = [Delta(u.grad F)]_6 (Lemma 1; 28 conditions,
12 invariant + 16 anti-invariant) on each part.  Expected kernels: invariant 7 (family 1, rotation about the axis,
2 scalings, 3 invariant junk), anti-invariant 4 (2 rotations, 2 anti-invariant junk).  A larger anti-invariant
kernel would signal first-order branches leaving G = 0 (into U).
usage: inv_branch.py jet_L10.npy"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; sys.argv = sys.argv[:1]
from inv_cont import masks, apolar
from vj import Stage, hom

X10 = np.load(args[0])
S10 = Stage(10, None)
S = Stage(9, None)
X = X10[S10.collev <= 9]
R = S.R
cm, rm = masks(S)
print("stage-9 residual (all rows):", np.abs(S.residual(X)).max())


def phi6_lin(X, V):
    chi, u = S.fields(X); chiV, uV = S.fields(V)
    B = [R.d(chi, k) for k in range(3)]; BV = [R.d(chiV, k) for k in range(3)]
    F = sum(R.mul(B[k], B[k]) for k in range(3))
    FV = 2 * sum(R.mul(B[k], BV[k]) for k in range(3))
    e = sum(R.mul(uV[k], R.d(F, k)) + R.mul(u[k], R.d(FV, k)) for k in range(3))
    le = sum(R.d(R.d(e, k), k) for k in range(3))
    return np.array([le[R.idx[m]] for m in hom(6)])


def phi6(X):
    chi, u = S.fields(X)
    B = [R.d(chi, k) for k in range(3)]
    F = sum(R.mul(B[k], B[k]) for k in range(3))
    e = sum(R.mul(u[k], R.d(F, k)) for k in range(3))
    le = sum(R.d(R.d(e, k), k) for k in range(3))
    return np.array([le[R.idx[m]] for m in hom(6)])


print("|Phi_6(X9)| =", np.abs(phi6(X)).max(), "(must vanish: X9 extends to stage 10)")
cs, rs = apolar(S)
J = S.jacobian(X)
Js = (rs[:, None] * J) * cs[None, :]
U_, s, Vt = np.linalg.svd(Js)
s = s / s[0]
r = int((s > 1e-12).sum())
print(f"full stage-9 Jacobian: rank {r}, dim T Z_9 = {S.nunk - r}, gap {s[r - 1]:.1e}|{s[r] if r < len(s) else 0:.1e}")
Ns = Vt[r:].T                                               # orthonormal tangent basis, apolar coordinates
# the involution acts by +1 on invariant columns (cm) and -1 on the others, also in apolar coordinates
def orth(M):
    u, sv, vt = np.linalg.svd(M, full_matrices=False)
    k = int((sv > 1e-6 * sv[0]).sum())
    return u[:, :k], sv
Pi = Ns.copy(); Pi[~cm] = 0
Pa = Ns.copy(); Pa[cm] = 0
Ti_s, svi = orth(Pi); Ta_s, sva = orth(Pa)
print(f"tangent space: invariant part {Ti_s.shape[1]}, anti-invariant part {Ta_s.shape[1]} (sum = dim T?); "
      f"smallest kept sv {svi[Ti_s.shape[1]-1]:.1e}, {sva[Ta_s.shape[1]-1]:.1e}; next {svi[Ti_s.shape[1]] if Ti_s.shape[1] < len(svi) else 0:.1e}, "
      f"{sva[Ta_s.shape[1]] if Ta_s.shape[1] < len(sva) else 0:.1e}")
Ti = Ti_s * cs[:, None]; Ta = Ta_s * cs[:, None]
# rows of Phi_6: the components that do not vanish identically on invariant jets
mons6 = hom(6)
inv_rows = np.array([(m[1] + m[2]) % 2 == 1 for m in mons6])   # u.grad F is ODD (u anti-invariant)
Di = np.array([phi6_lin(X, Ti[:, k]) for k in range(Ti.shape[1])]).T
Da = np.array([phi6_lin(X, Ta[:, k]) for k in range(Ta.shape[1])]).T
print(f"equivariance check: |inv tangent -> anti rows| {np.abs(Di[~inv_rows]).max():.1e}, "
      f"|anti tangent -> inv rows| {np.abs(Da[inv_rows]).max():.1e}")
for name, D, rows in (("invariant", Di, inv_rows), ("anti-invariant", Da, ~inv_rows)):
    M = D[rows]
    sv = np.linalg.svd(M, compute_uv=False)
    sv = sv / sv[0]
    rk = int((sv > 1e-9).sum())
    print(f"{name}: {M.shape[0]} conditions on {M.shape[1]} tangent dims: rank {rk}, kernel {M.shape[1] - rk}; "
          f"singular values/s0 tail: " + " ".join(f"{v:.1e}" for v in sv[-6:]))
