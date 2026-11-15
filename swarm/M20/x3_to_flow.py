"""Check of the normal form / flow form on NON-symmetric data: X3's certified stage-9 jet (Cartesian, M16's layout).
   From (chi, u): B = grad chi, F = |B|^2, psi with grad psi = u x B, t with B.grad t = 1, u.grad t = 0; invert
   x -> (psi - psi0, t, chi - chi0) to get Y(psi,t,chi); check
     (1) F o Y independent of chi,  (2) Y_t x Y_psi = Y_t + F Y_chi,  (3) det(Y_psi, Y_chi, Y_t) = 1   (to the stage order)
   and feed (Y_0, F) to flowjet.resid at w = 8."""
import sys, json
import numpy as np
sys.path.insert(0, 'swarm/M16')
import vj
src = sys.argv[1] if len(sys.argv) > 1 else 'swarm/X3/runs/certcenter_decimal.json'
L = 9
d = json.load(open(src))
X = np.array([float(s) for s in d['coefficients']])
S = vj.Stage(L)
R = S.R                                   # monomials (x,y,z) up to degree 9
chi, u = S.fields(X)
u = list(u)
deg = R.deg
lam = float(sys.argv[2]) if len(sys.argv) > 2 else 0.12      # dilation x -> lam x (a symmetry of E): chi_k -> lam^(k-1) chi_k, u_k -> lam^k u_k
chi = chi*lam**(deg - 1.0); u = [c*lam**deg for c in u]
print('dilation lam =', lam)
def trunc(a, n):
    a = a.copy(); a[deg > n] = 0; return a
B = [R.d(chi, k) for k in range(3)]                      # degree <= 8
F = sum(R.mul(B[k], B[k]) for k in range(3))             # valid to degree 8
cr = lambda a, b: [R.mul(a[1], b[2]) - R.mul(a[2], b[1]), R.mul(a[2], b[0]) - R.mul(a[0], b[2]), R.mul(a[0], b[1]) - R.mul(a[1], b[0])]
gpsi = [trunc(c, 8) for c in cr(u, B)]                   # grad psi, valid to degree 8
# integrate: psi with d_k psi = gpsi_k (least squares, degree by degree)
Dm = [R.dmat(k) for k in range(3)]
A = np.vstack(Dm); rhs = np.concatenate(gpsi)
sel = deg >= 1
psi = np.zeros(R.n); sol = np.linalg.lstsq(A[:, sel], rhs, rcond=None)
psi[sel] = sol[0]
print('integrability of u x B (max residual of grad psi - u x B, degrees <= 8): %.2e' % np.abs(A @ psi - rhs).max())
# t: B.grad t = 1, u.grad t = 0 (to degree 8); gauge fixed by minimal norm
MB = sum(R.mulmat(trunc(B[k], 8)) @ Dm[k] for k in range(3))
Mu = sum(R.mulmat(trunc(u[k], 8)) @ Dm[k] for k in range(3))
t = np.zeros(R.n); tres = 0.0
for dd in range(1, 10):
    rows = deg == dd - 1; cols = deg == dd
    rhsB = -(MB[rows] @ t); rhsu = -(Mu[rows] @ t)
    if dd == 1: rhsB = rhsB + 1.0
    Ad = np.vstack([MB[np.ix_(rows, cols)], Mu[np.ix_(rows, cols)]])
    bb = np.concatenate([rhsB, rhsu])
    sol = np.linalg.lstsq(Ad, bb, rcond=1e-10)[0]
    t[cols] = sol; tres = max(tres, np.abs(Ad @ sol - bb).max()/max(1.0, np.abs(sol).max()))
print('t equations (B.grad t = 1, u.grad t = 0), relative residual, degrees <= 8: %.2e; max |t_d| by degree:' % tres,
      ['%.1e' % np.abs(t[deg == k]).max() for k in range(1, 10)])
chi0 = chi.copy(); chi0[0] = 0.0
Qm = [psi, t, chi0]                                      # q = (psi - psi0, t, chi - chi0) as series in x
# Jacobian check
gr = lambda f: [R.d(f, k) for k in range(3)]
g1, g2, g3 = gr(psi), gr(chi0), gr(t)
detq = sum(R.mul(a, b) for a, b in zip(g1, cr(g2, g3)))
detq = trunc(detq, 8); detq[0] -= 1
print('det(grad psi, grad chi, grad t) - 1 (degrees <= 8): %.2e' % np.abs(detq).max())
# composition and inversion
def compose(f, Ymap):
    """f(Y(q)) for a series f in x and Y = (Y1,Y2,Y3) series in q without constant terms"""
    out = np.zeros(R.n); powc = {(0, 0, 0): None}
    one = np.zeros(R.n); one[0] = 1.0
    cache = {(0, 0, 0): one}
    for i, m in enumerate(R.mons):
        if m not in cache:
            for k in range(3):
                if m[k] > 0:
                    mm = list(m); mm[k] -= 1
                    cache[m] = R.mul(cache[tuple(mm)], Ymap[k]); break
        if f[i] != 0.0:
            out = out + f[i]*cache[m]
    return out
A0 = np.array([[Qm[r][R.idx[tuple(int(k == c) for k in range(3))]] for c in range(3)] for r in range(3)])   # dq/dx at 0
A0i = np.linalg.inv(A0)
qid = [np.zeros(R.n) for _ in range(3)]
for r in range(3):
    qid[r][R.idx[tuple(int(k == r) for k in range(3))]] = 1.0
Y = [sum(A0i[c, r]*qid[r] for r in range(3)) for c in range(3)]
for it in range(L + 2):
    E = [compose(Qm[r], Y) - qid[r] for r in range(3)]
    Y = [Y[c] - sum(A0i[c, r]*E[r] for r in range(3)) for c in range(3)]
print('inversion residual Q(Y(q)) - q: %.2e' % max(np.abs(compose(Qm[r], Y) - qid[r]).max() for r in range(3)))
Fq = compose(trunc(F, 8), Y)
chidep = np.array([abs(Fq[i]) for i, m in enumerate(R.mons) if m[2] > 0 and sum(m) <= 8])
print('F as a function of (psi,t,chi): max |coefficient with chi-exponent > 0|, degrees <= 8: %.2e   (F0 = %.6f)' % (chidep.max(), Fq[0]))
# flow form in the ring with q = (psi, t, chi) in slots (0, 1, 2)
Yp = [R.d(c, 0) for c in Y]; Yt = [R.d(c, 1) for c in Y]; Yc = [R.d(c, 2) for c in Y]
lhs = cr(Yt, Yp)
res = [trunc(lhs[k] - Yt[k] - R.mul(Fq, Yc[k]), 8) for k in range(3)]
print('flow form  Y_t x Y_psi - Y_t - F Y_chi  (degrees <= 8): %.2e' % max(np.abs(r_).max() for r_ in res))
dj = trunc(sum(R.mul(a, b) for a, b in zip(Yp, cr(Yc, Yt))), 8); dj[0] -= 1
print('det(Y_psi, Y_chi, Y_t) - 1 (degrees <= 8): %.2e' % np.abs(dj).max())
# intrinsic data at the base point
G0 = Fq[R.idx[(0, 1, 0)]]
Fpp, Fpt, Ftt, Fp = 2*Fq[R.idx[(2, 0, 0)]], Fq[R.idx[(1, 1, 0)]], 2*Fq[R.idx[(0, 2, 0)]], Fq[R.idx[(1, 0, 0)]]
print('G0 = F_t = %.6f,  dF^dG ~ F_psi F_tt - F_t F_psi_t = %.6f' % (G0, Fp*Ftt - G0*Fpt))
y0 = [np.array([c[R.idx[(1, 0, 0)]], c[R.idx[(0, 1, 0)]], c[R.idx[(0, 0, 1)]]]) for c in Y]   # rows: components; cols: d_psi, d_t, d_chi
Ypsi0 = np.array([y0[k][0] for k in range(3)]); Yt0 = np.array([y0[k][1] for k in range(3)]); Yc0 = np.array([y0[k][2] for k in range(3)])
p0 = 1.0/ (np.dot(np.cross(Yc0, Yt0), np.cross(Yc0, Yt0)))**0   # placeholder
gradpsi = np.cross(Yc0, Yt0)      # grad psi = d_chi x d_t (unit Jacobian, orientation (psi, chi, t))
print('p = |grad psi|^2 = %.6f, |u|^2 = %.6f, check F|u|^2 - 1 = %.6f' % (gradpsi @ gradpsi, Yc0 @ Yc0, Fq[0]*(Yc0 @ Yc0) - 1))
# feed into flowjet
import jax.numpy as jnp
from flowjet import make
w = 8
Sf = make(w)
def to2d(c, maxdeg):
    return np.array([c[R.idx[(i, j, 0)]] if i + j <= maxdeg else 0.0 for (i, j) in Sf['mons']])
Y0f = [to2d(c, w + 1) for c in Y]
for a in Y0f: a[0] = 0.0
Ff = to2d(Fq, w)
xf = Sf['pack'](Y0f, Ff)
rf = np.asarray(Sf['resid'](jnp.asarray(xf)))
print('flowjet residual at stage 9 (165 Taylor coefficients of K): max %.2e' % np.abs(rf).max())
np.save('swarm/M20/runs/x3_flow_w8.npy', xf)
# strain at the base point: d_chi gamma, gamma_ij = Y_i . Y_j (i,j in psi,t) ; uses the chi-linear part of Y
def coef(c, m): return c[R.idx[m]]
dY = lambda m: np.array([coef(c, m) for c in Y])
Ypsi_c = dY((1, 0, 1)); Yt_c = dY((0, 1, 1))            # d_chi of Y_psi, Y_t at 0
gam = np.array([[Ypsi0 @ Ypsi0, Ypsi0 @ Yt0], [Ypsi0 @ Yt0, Yt0 @ Yt0]])
h = np.array([[2*Ypsi0 @ Ypsi_c, Ypsi0 @ Yt_c + Ypsi_c @ Yt0], [Ypsi0 @ Yt_c + Ypsi_c @ Yt0, 2*Yt0 @ Yt_c]])
gi = np.linalg.inv(gam)
print('det gamma - F = %.2e, tr_gamma(d_chi gamma) = %.2e, |d_chi gamma|_gamma = %.6f' % (np.linalg.det(gam) - Fq[0], np.trace(gi @ h), np.sqrt(np.trace(gi @ h @ gi @ h))))
