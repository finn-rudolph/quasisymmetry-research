"""New conditions of stage N1 on the low jet, restricted to the tangent space of pi_K0(Z_N0) at a solution of Z_N0.
Usage: newcond.py file.npy N0 K0 N1 [free]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import Chart, Elim

f, N0, K0, N1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
kw = dict(fix_Xe=1.0, fix_C=0.7)
So = Chart(N0, **kw)
z = np.load(f)


def conds(N, y=None):
    S = Chart(N, **kw)
    y = S.pad_from(So, z) if N > N0 else np.array(z)
    E = Elim(S, K0)
    yL, _ = E.split(y)
    M, h = E.Mh(yL)
    U, sv, Vt = np.linalg.svd(M, full_matrices=False)
    r = int(np.sum(sv > 1e-10 * sv[0]))
    w = -Vt[:r].T @ ((U[:, :r].T @ h) / sv[:r])
    rH = M @ w + h
    J = E.JL(yL, w)
    Ur = U[:, :r]
    JH = J[E.eH]
    return J[E.eL], JH - Ur @ (Ur.T @ JH), rH, sv, r


JLo, Jr0, r0, sv0, rk0 = conds(N0)
_, Jr1, r1, sv1, rk1 = conds(N1)
A = np.vstack([JLo, Jr0])
u, s, vt = np.linalg.svd(A)
ra = int(np.sum(s > 1e-9 * s[0]))
T7 = vt[ra:].T
print(f"dim T pi_{K0}(Z_{N0}) = {T7.shape[1]} (rank of low+N0 conditions {ra}; smallest kept sv {s[ra-1]:.1e}, next {s[ra] if ra < len(s) else 0:.1e})")
B = Jr1 @ T7
ub, sb, vb = np.linalg.svd(B, full_matrices=False)
print(f"N1={N1}: |r_H|={np.linalg.norm(r1):.2e}; sv of new-condition Jacobian on T pi(Z_N0): " +
      " ".join(f"{v:.1e}" for v in sb[:12]))
proj = ub.T @ r1
print("   r_H components along the left singular vectors: " + " ".join(f"{v:+.1e}" for v in proj[:12]))
print(f"   sv(M_N1) around rank {rk1}: " + " ".join(f"{v:.1e}" for v in sv1[rk1 - 6:rk1 + 2]))
for k in (1, 2, 3, 4):
    st = -vb[:k].T @ (proj[:k] / sb[:k])
    print(f"   step using top {k} directions: |step| = {np.linalg.norm(st):.2e}, residual left = {np.linalg.norm(r1 + B @ st):.2e}")
