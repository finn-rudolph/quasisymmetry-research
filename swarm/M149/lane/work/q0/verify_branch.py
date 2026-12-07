"""Independent verification, in the CHART, that the linear test of Proposition 8 fails at a helix with q != 0 found
by work/q0/branch3.py (float).  Input: qI t0 omF lGG mFGG nu  (omega = 1, reversible constants, q = i*qI); the input is first
refined by least squares on the kernel condition of branch3.py at exactly this qI.

 (a) chart point x of the helix with all constants (level-5 constants from branch2.base_consts); rows R0..R7 at x;
 (b) J = dD(x): eigenvalue nearest i*nu, eigenvector v;  dR_i(x).v for i = 0..7, normalised by |dR_i(x)|;
 (c) eps-test on the definitions of BRIEF.md: residuals of item 1 and the ten q-form rows on the perturbed helix
     are quadratic in eps.

    python3 work/q0/verify_branch.py QI T0 OMF LGG MFGG NU
"""
import sys; sys.path.insert(0, 'work'); sys.path.insert(0, 'work/q0')
import numpy as np, num, hopf_lib as H, linper as LP, branch2 as B, branch3     # branch3 switches B.Mmat to the analytic linearisation
from num import ALL
np.set_printoptions(linewidth=220, precision=2, suppress=False, formatter={'float': lambda x: f'{x:.1e}'})
qI, t0, omF, lGG, mFGG, nu = [float(a) for a in sys.argv[1:7]]
# refine the input (which is usually rounded) at exactly this qI
from scipy.optimize import least_squares
p0 = np.array([t0, omF, lGG, mFGG, nu]); sc0 = np.linalg.norm(B.Mmat(p0, qI)[0], axis=1)
sref = least_squares(B.resid, p0, args=(qI, sc0), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=60, x_scale='jac')
t0, omF, lGG, mFGG, nu = sref.x
print(f"refined point: q = {qI!r} i, t = {t0!r}, omF = {omF!r}, lGG = {lGG!r}, mFGG = {mFGG!r}, nu = {nu!r}   (moved by {np.linalg.norm(sref.x - p0):.1e})")
c, defect, base = B.base_consts(t0, qI, omF, lGG, mFGG)
print(f"constants: hF={c['hF']:.10f} hFF={c['hFF']:.10f} lFF={c['lFF']:.10f} hFFF={c['hFFF']:.10f} mFFF={c['mFFF']:.10f} hFFFF={c['hFFFF']:.10f}; q-form rows at the helix: {base:.1e}")
# (a) chart point
z = np.array([t0, 0.0, qI, omF, 0.0, 0.0, lGG])
x, tau = H.stationary(z)
for name in ('hF', 'hFF', 'lFF'):
    print(f"   chart value of {name}: {x[ALL.index(name)]:.10f}  (q-form: {c[name]:.10f})")
for name in ('hFFF', 'hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG'):
    x[ALL.index(name)] = c[name]
rows = [LP.FP(r.E, r.c) for r in num.ROWS]
absrows = [LP.FP(r.E, abs(r.c)) for r in num.ROWS]
print("(a) chart rows R0..R7 at the helix, |R_i| / (sum of the absolute values of the terms of R_i):", np.array([abs(r(x)) / abs(ar(abs(x))) for r, ar in zip(rows, absrows)]))
J = np.array([num.chartgrad(f, x) for f in num.FIELD])
ev, vec = np.linalg.eig(J)
k = int(np.argmin(abs(ev - 1j * nu))); v = vec[:, k] / np.linalg.norm(vec[:, k])
print("(b) eigenvalues of dD:", " ".join(f"{e_:.6f}" for e_ in np.sort_complex(ev)), f"\n    eigenvalue nearest i nu: {ev[k]:.3e}  (nu = {nu:.10f});  |D(x)| = {max(abs(f(x)) if callable(f) else 0 for f in [LP.FP(f.E, f.c) for f in num.FIELD]):.1e}")
g = [abs(LP.dirder(r, x, v)) / np.linalg.norm(num.chartgrad(num.ROWS[i], x)) for i, r in enumerate(rows)]
print("    |dR_i.v| / |dR_i|, i = 0..7:", np.array(g))
g2 = [abs(LP.dirder(r, x, v)) / sum(abs(v[j] * r.der[j](x)) for j in range(7) if r.der[j] is not None) for r in rows]
print("    |dR_i.v| / sum_j |v_j d_j R_i|, i = 0..7:", np.array(g2))
others = [kk for kk in range(7) if kk != k]
for kk in others[:2]:
    vv = vec[:, kk] / np.linalg.norm(vec[:, kk])
    print(f"    for comparison, the same for the eigenvector of the eigenvalue {ev[kk]:.4f}:", np.array([abs(LP.dirder(r, x, vv)) / sum(abs(vv[j] * r.der[j](x)) for j in range(7) if r.der[j] is not None) for r in rows]))
# (c) eps-test
p = np.array([t0, omF, lGG, mFGG, nu])
sc = np.linalg.norm(B.Mmat(p, qI)[0], axis=1)
r, S, w, c2, defect, base = B.kernel(p, qI, sc)
T, Q, Qb = w
M = 32; s = np.arange(M) * (2 * np.pi / nu) / M; kk = np.fft.fftfreq(M, d=1.0 / M) * nu
d = lambda f: np.fft.ifft(1j * kk * np.fft.fft(f)); e = np.exp(1j * nu * s)
def resid(eps):
    t = t0 + eps * (T * e + np.conj(T * e)).real; q = 1j * qI + eps * (Q * e + np.conj(Qb * e))
    a, qs, qbs = B.jets(t, q, d)
    out = [abs(d(a) - (c['hF'] - a * a - 2 * B.dl * t * q)).max()]
    vals = np.array([B.evalrows(c, t, a, qs, qbs, i, list(B.qform.ROWS)) for i in range(0, M, 4)])
    return np.array(out + list(abs(vals).max(axis=0)))
r1, r2 = resid(2e-3 * abs(qI)), resid(1e-3 * abs(qI))
print(f"(c) singular values of M: {S}; mode (T,Q,Qb) = {w}")
if S[-1] > 1e-10 * S[0]:
    print("    WARNING: the refinement did not reach a zero of sigma_min; this point is NOT on a curve of failing helices")
print("    eps-test, ratio of residuals at eps = 2e-3|q| and 1e-3|q| (4 = quadratic), item 1 and the ten rows:", r1 / r2)
print("    residuals at the smaller eps:", r2)

# (d) hypotheses (H1), (H2) of Proposition 10 in the chart
print("(d) Proposition 10.  (H1): eigenvalues of dD and, for each eigenvector, max_i |dR_i.v'| / sum_j |v'_j d_j R_i| over i = 0,1,2,5:")
for kk in range(7):
    vv = vec[:, kk] / np.linalg.norm(vec[:, kk])
    val = max(abs(LP.dirder(rows[i], x, vv)) / sum(abs(vv[j] * rows[i].der[j](x)) for j in range(7) if rows[i].der[j] is not None) for i in (0, 1, 2, 5))
    print(f"      lambda = {ev[kk]:.6f}:  {val:.2e}" + ("   <- the mode" if kk == k else ""))
print(f"      smallest distance between eigenvalues: {min(abs(ev[i] - ev[j]) for i in range(7) for j in range(i)):.3f};  distance of 2 i nu from the spectrum: {min(abs(ev - 2j * nu)):.3f}")
field = [LP.FP(f.E, f.c) for f in num.FIELD]
h = 1e-5
def second(f):                      # f''(v, v), by a central difference of the exact first derivative along the complex direction v
    xp = x.astype(complex).copy(); xm = xp.copy(); xp[:7] += h * v; xm[:7] -= h * v
    return (LP.dirder(f, xp, v) - LP.dirder(f, xm, v)) / (2 * h)
f2 = np.array([second(f) for f in field]) / 4
Y = np.linalg.solve(2j * nu * np.eye(7) - J, f2)
print("    (H2): second harmonic.  Y = (2 i nu - J)^{-1} D''(v,v)/4;  |dR_i.Y + R_i''(v,v)/4| / (|dR_i.Y| + |R_i''(v,v)/4|), i = 0..7:")
g = []
for r in rows:
    a1 = LP.dirder(r, x, Y); a2 = second(r) / 4
    g.append(abs(a1 + a2) / (abs(a1) + abs(a2)))
print("     ", np.array(g), "  (nonzero for some i in {0,1,2,5}  =>  (H2) holds)")
