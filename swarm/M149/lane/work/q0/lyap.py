"""Does the chart flow D (item 1, C3, W11 only; no constraints) have non-constant periodic orbits near a reversible
elliptic helix?  (float; test of idea 15 in result.md)

Real coordinates y = (t, Re c, Im c, Re a, Re u, Im u, Im eta) of the real chart points (d = conj c, v = conj u,
eta imaginary, a = Re a + i t for omega = 1; BRIEF.md).  Shooting: unknowns (y0, L), residuals  Phi_L(y0) - y0  (7),  a phase condition and an
amplitude condition  (y0 - y*) . Re(e) = eps |Re e|^2,  e = eigenvector of the real Jacobian for i nu.

    python3 -u work/q0/lyap.py QI T0 OMF LGG MFGG NU EPS [MAX_NFEV]
"""
import sys; sys.path.insert(0, 'work'); sys.path.insert(0, 'work/q0')
import numpy as np, num, hopf_lib as H, linper as LP, branch2 as B, branch3
from num import ALL
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
np.set_printoptions(linewidth=200, precision=6, suppress=True)
qI = float(sys.argv[1]); p0 = np.array([float(a) for a in sys.argv[2:7]]); eps = float(sys.argv[7])
sc0 = np.linalg.norm(B.Mmat(p0, qI)[0], axis=1)
p = least_squares(B.resid, p0, args=(qI, sc0), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=60, x_scale='jac').x
c = B.kernel(p, qI, sc0)[3]; t0, omF, lGG, mFGG, nu = p
x, tau = H.stationary(np.array([t0, 0.0, qI, omF, 0.0, 0.0, lGG]))
for name in ('hFFF', 'hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG'):
    x[ALL.index(name)] = c[name]
field = [LP.FP(f.E, f.c) for f in num.FIELD]; rows = [LP.FP(r.E, r.c) for r in num.ROWS]
def toP(y):
    P = x.astype(complex).copy()
    P[0] = y[0]; P[1] = y[1] + 1j * y[2]; P[2] = y[1] - 1j * y[2]; P[3] = y[3] + 1j * y[0]; P[4] = y[4] + 1j * y[5]; P[5] = y[4] - 1j * y[5]; P[6] = 1j * y[6]
    return P
def rhs(s, y):
    P = toP(y); Dv = [f(P) for f in field]
    return np.array([Dv[0].real, Dv[1].real, Dv[1].imag, Dv[3].real, Dv[4].real, Dv[4].imag, Dv[6].imag])
ystar = np.array([t0, 0.0, qI, 0.0, x[4].real, x[4].imag, x[6].imag])
rng = np.random.default_rng(1); yt = ystar + 0.05 * rng.normal(size=7); P = toP(yt); Dv = [f(P) for f in field]
print("reality of D at a random real point (should be ~0):", abs(Dv[0].imag), abs(Dv[2] - np.conj(Dv[1])), abs(Dv[3].imag - Dv[0].real), abs(Dv[5] - np.conj(Dv[4])), abs(Dv[6].real), "; |D(y*)| =", np.linalg.norm(rhs(0, ystar)))
h = 1e-6; Jr = np.array([(rhs(0, ystar + h * e_) - rhs(0, ystar - h * e_)) / (2 * h) for e_ in np.eye(7)]).T
ev, vec = np.linalg.eig(Jr); k = int(np.argmin(abs(ev - 1j * nu))); e = vec[:, k]; e = e / np.linalg.norm(e)
print("eigenvalues of the real Jacobian:", np.sort_complex(ev), " mode:", ev[k])
er, ei = e.real, e.imag
def flow(y0, L):
    return solve_ivp(rhs, (0, L), y0, method='DOP853', rtol=1e-11, atol=1e-13).y[:, -1]
def res(z):
    y0, L = z[:7], z[7]
    return np.concatenate([flow(y0, L) - y0, [(y0 - ystar) @ ei / np.linalg.norm(ei), ((y0 - ystar) @ er - eps * (er @ er)) / np.linalg.norm(er)]])
z0 = np.concatenate([ystar + eps * er, [2 * np.pi / nu]])
print(f"eps = {eps}: start |closing| = {np.linalg.norm(res(z0)[:7]):.2e}", flush=True)
s = least_squares(res, z0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=int(sys.argv[8]) if len(sys.argv) > 8 else 25, x_scale='jac')
r = res(s.x); y0, L = s.x[:7], s.x[7]
sol = solve_ivp(rhs, (0, L), y0, method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True)
ss = np.linspace(0, L, 41); Y = sol.sol(ss)
amp = np.abs(Y - ystar[:, None]).max(axis=1)
print(f"after least squares: |closing| = {np.linalg.norm(r[:7]):.2e}, side conditions {r[7]:.1e} {r[8]:.1e}; period L = {L:.8f} (2 pi/nu = {2 * np.pi / nu:.8f}); |y0 - y*| = {np.linalg.norm(y0 - ystar):.4f}")
print("   max |y(s) - y*| per coordinate (t, Re c, Im c, Re a, Re u, Im u, Im eta):", amp)
rv = np.array([[abs(r_(toP(Y[:, i]))) for r_ in rows] for i in range(0, 41, 4)])
print("   max over the orbit of |R_i|, i = 0..7 (chart rows; they vanish at y*):", rv.max(axis=0))
