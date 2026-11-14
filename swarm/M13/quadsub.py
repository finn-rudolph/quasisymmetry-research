"""M5: quadratic model of the breaking residual in a subspace (is there a nearby minimum, or can the breaking go
on falling?).  At a saved field: Jacobian J (boz3, iota eliminated by projection), SVD, subspace S = the m right
singular vectors with the largest |u_k . r| (where the residual still has weight; these are the ill-conditioned
directions), second derivatives Q_ij = d2 r[v_i, v_j] by finite differences of the actual residual (iota refit,
axis-relative lines).  Prints: eigenvalues of the Hessian of f = |r|^2 restricted to S (J^T J and r.Q parts),
the minimum of the quartic model |r + A t + Q[t,t]/2|^2 over t, and the actual residual there.
usage: quadsub.py NAME REF FIELD K "rho1,.." transits nhel m h"""
import sys, numpy as np
argv = sys.argv[1:]
m, hh = int(argv[7]), float(argv[8])
sys.argv = ["boz3.py"] + argv[:7] + ["0", "0", "_qs"]
src = open("swarm/M13/boz3.py").read().split("if os.environ.get(\"BZ_CHECK\"):")[0]
exec(src)
from scipy.optimize import least_squares
nl = len(ss)
J = jacobian(a, iotas)
Ja, Ji = J[:, :K], J[:, K:]
Qi, _ = np.linalg.qr(Ji)
Jt = Ja - Qi @ (Qi.T @ Ja)                                # iota eliminated (variable projection)
rt = r - Qi @ (Qi.T @ r)
U, Sv, Wt = np.linalg.svd(Jt, full_matrices=False)
g = U.T @ rt
order = np.argsort(-np.abs(g))[:m]
print("residual %.3e (projected %.3e); chosen directions: sigma/sigma0 = " % (np.linalg.norm(r), np.linalg.norm(rt))
      + " ".join("%.1e" % (Sv[k] / Sv[0]) for k in order), flush=True)
print("  share of |r|^2 per direction: " + " ".join("%.3f" % (g[k] ** 2 / (rt @ rt)) for k in order), flush=True)
Vs = Wt[order].T                                           # [K, m]
A = Jt @ Vs


def R(t):
    io = list(iotas)
    return evaluate(a + Vs @ t, io)[0]


r0 = R(np.zeros(m))
E = np.eye(m) * hh
Rp = [R(E[i]) for i in range(m)]
Rm = [R(-E[i]) for i in range(m)]
Q = np.zeros((m, m, r0.size))
for i in range(m):
    Q[i, i] = (Rp[i] - 2 * r0 + Rm[i]) / hh ** 2
    for j in range(i):
        Q[i, j] = Q[j, i] = (R(E[i] + E[j]) - Rp[i] - Rp[j] + r0) / hh ** 2
lin_err = max(np.linalg.norm((Rp[i] - Rm[i]) / (2 * hh) - A[:, i]) / np.linalg.norm(A[:, i]) for i in range(m))
print(f"  first-derivative check (FD vs J): max rel err {lin_err:.1e}; |Q_ii| = " + " ".join("%.2f" % np.linalg.norm(Q[i, i]) for i in range(m)), flush=True)
H1 = A.T @ A; H2 = np.einsum('n,ijn->ij', r0, Q)
ev = np.linalg.eigvalsh(H1 + H2)
print("  Hessian/2 in S: eig(J^T J) " + " ".join("%.1e" % v for v in np.linalg.eigvalsh(H1)), flush=True)
print("                  eig(r.Q)   " + " ".join("%.1e" % v for v in np.linalg.eigvalsh(H2)), flush=True)
print("                  eig(sum)   " + " ".join("%.1e" % v for v in ev), flush=True)
model = lambda t: r0 + A @ t + 0.5 * np.einsum('i,j,ijn->n', t, t, Q)
mjac = lambda t: A + np.einsum('j,ijn->ni', t, Q)
best = None
for trial in range(8):
    t0 = np.zeros(m) if trial == 0 else np.random.default_rng(trial).normal(size=m) * 3e-3
    sol = least_squares(model, t0, jac=mjac, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    val = np.linalg.norm(model(sol.x))
    if best is None or val < best[0]:
        best = (val, sol.x)
    print(f"  model minimum from start {trial}: {val:.3e} at |t| {np.linalg.norm(sol.x):.2e}", flush=True)
val, t = best
for sc in (0.25, 0.5, 1.0):
    ra_ = R(sc * t)
    print(f"  actual residual at {sc:.2f} x model optimum (|t| {sc*np.linalg.norm(t):.2e}): {np.linalg.norm(ra_):.3e}  (model {np.linalg.norm(model(sc * t)):.3e})", flush=True)
