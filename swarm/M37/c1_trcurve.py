"""M37 c1: the invariant core of M36's component Y' under the motion along the axis, from stage-9 data only.

On Y' (a 3-fold in essential coordinates) Proposition T requires the acceleration defect
    a(y) = (D~s1, D~s2)(y) - (D~s1, D~s2)_tangent(y)   in R^2
to vanish at every jet that extends to stage 10 (in particular at every jet on an axis of an actual solution).
C := {a = 0} is a curve in Y'.  An axis arc with strain must therefore have its stage-9 jets ON C, and its velocity
(the lift of v to T_y Y') must be TANGENT to C.  The script
  1. goes from a given jet of Y' to C by Newton's method in local coordinates of Y' (three tangent directions,
     Gauss-Newton projection back to the variety after each step);
  2. follows C in both directions and prints at each point: the second jet, |a|, the angle between the lifted velocity
     and the tangent of C (in the 3-dimensional tangent space, metric of the second-jet space), M36's stage-10
     extension defect rho_10, and det Q, W0, |S|.
usage: c1_trcurve.py jets.npz idx [nsteps=10] [h=0.05] [out.npz: the points found on C]"""
import sys, time
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetsys import JetSys
from jetlib import Solver, PARNAMES
from axis import series_from_jet, AxisData

src, ix = sys.argv[1], int(sys.argv[2])
nsteps = int(sys.argv[3]) if len(sys.argv) > 3 else 10
h = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
sv = Solver(9, 'k'); S = sv.S
fidx = {int(i): j for j, i in enumerate(sv.free)}
C5 = np.array([[1, 0, 1, 0, 0], [0, 0, 0, -0.5, 0.5], [0, 1, 0, 0.5, 0.5], [0, 0, 1, 0, 0], [0, 0, 0, 0.5, 0.5]])
S10 = JetSys(10)
key10 = {c: i for i, c in enumerate(S10.cols)}
map10 = np.array([key10[c] for c in S.cols])


def rho10(X):
    lam = sv.dilation(X)
    Z = np.zeros(S10.n); Z[map10] = X; Z[S10.collev >= 7] = 0
    rows = np.nonzero(S10.rowlev >= 7)[0]; cols = np.nonzero(S10.collev >= 7)[0]
    rs = lam ** (-(S10.rowlev[rows] - 1.0)); cs = lam ** (S10.collev[cols] - 1.0)
    b = S10.residual(Z)[rows] * rs
    M = rs[:, None] * S10.jacobian(Z)[np.ix_(rows, cols)] * cs[None, :]
    xs, *_ = np.linalg.lstsq(M, -b, rcond=1e-11)
    return np.linalg.norm(M @ xs + b) / np.linalg.norm(b)


def analyse(X):
    """returns dict: a (accel. defect), E (3 essential tangent directions, free coords), their second-jet images, v, v_tan lift"""
    null, N, gap = sv.tangent(X)
    Pm = np.array([N[fidx[sv.par_idx[nm]]] for nm in PARNAMES])
    U, s, Vt = np.linalg.svd(Pm, full_matrices=False)
    r = int((s > 1e-7 * s[0]).sum())
    E = N @ Vt[:r].T                       # free-coordinate directions; pi_2(E) = U[:, :r] * s[:r]
    PE = U[:, :r] * s[:r]
    R, chi, u = series_from_jet(S, X, 4)
    A = AxisData(R, chi, u)
    ik = R.inv(A.kappa)
    q = [R.mul(f, ik) for f in (A.P, A.T, A.u11, A.u12, A.u21)]
    v = np.array([R.mul(ik, A.D(f))[0] for f in q])
    w = C5 @ v
    M = C5 @ PE
    xs, *_ = np.linalg.lstsq(M[:3], w[:3], rcond=None)      # tangent vector with the three universal components
    wt = M @ xs
    a = np.array([w[3] - wt[3], w[4] - wt[4]])
    return dict(a=a, E=E, PE=PE, v=v, lift=xs, null=null, rank=r, q=np.array([f[0] for f in q]), W0=A.W[0], dQ=A.detQ[0],
                S=np.hypot(A.s1[0], A.s2[0]))


def move(X, E, t):
    Y = X.copy(); Y[sv.free] += E @ t
    Y, f, it, st = sv.gn_stage(Y, 9, maxit=25)
    return sv.polish(Y, 2), f


def jac_a(X, d, eps=1e-5):
    Jm = np.zeros((2, 3))
    for k in range(3):
        t = np.zeros(3); t[k] = eps
        Y, f = move(X, d['E'], t)
        Jm[:, k] = (analyse(Y)['a'] - d['a']) / eps
    return Jm


def to_curve(X, tol=1e-9, maxit=25):
    for it in range(maxit):
        d = analyse(X)
        na = np.linalg.norm(d['a'])
        if na < tol:
            return X, d, True
        Jm = jac_a(X, d)
        t = -np.linalg.pinv(Jm) @ d['a']
        nt = np.linalg.norm(d['PE'] @ t)
        if nt > 0.2:
            t *= 0.2 / nt
        X, f = move(X, d['E'], t)
        if f > 1e-8:
            return X, d, False
    return X, d, False


def report(tag, X, d, Jm):
    # tangent of C in the coordinates t of T_y Y': kernel of the 2x3 Jacobian of a
    _, s, Vt = np.linalg.svd(Jm)
    tc = Vt[2]
    pc = d['PE'] @ tc; pl = d['PE'] @ d['lift']
    cosang = abs(pc @ pl) / (np.linalg.norm(pc) * np.linalg.norm(pl))
    ang = np.degrees(np.arccos(min(1.0, cosang)))
    print('%s q = %s | W0 %+.3f detQ %+.4f |S| %.3f | |a| %.1e | angle(velocity, C) = %5.1f deg | rho_10 = %.2e | sv(Da) %.1e %.1e'
          % (tag, ' '.join('%+.4f' % c for c in d['q']), d['W0'], d['dQ'], d['S'], np.linalg.norm(d['a']), ang, rho10(X), s[0], s[1]), flush=True)
    return tc


t0 = time.time()
X = sv.polish(np.load(src)['X'][ix].copy())
d = analyse(X)
print('start: q = %s, |a| = %.3e, rho_10 = %.2e' % (' '.join('%+.4f' % c for c in d['q']), np.linalg.norm(d['a']), rho10(X)), flush=True)
X, d, ok = to_curve(X)
print('Newton to C: %s (|a| = %.2e, %.0f s)' % ('converged' if ok else 'FAILED', np.linalg.norm(d['a']), time.time() - t0), flush=True)
if not ok:
    raise SystemExit
Jm = jac_a(X, d)
tc0 = report('  C  0:', X, d, Jm)
saved = [X.copy()]
outnpz = sys.argv[5] if len(sys.argv) > 5 else ''
for sgn in (+1, -1):
    Y, dY, tc = X.copy(), d, sgn * tc0
    for k in range(1, nsteps + 1):
        step = h / max(np.linalg.norm(dY['PE'] @ tc), 1e-12)
        Yn, f = move(Y, dY['E'], step * tc)
        Yn, dn, ok = to_curve(Yn)
        if not ok or dn['null'] != 26:
            print('  step failed (%s, nullity %d)' % (ok, dn['null'])); break
        Jn = jac_a(Yn, dn)
        tprev = dY['PE'] @ tc
        tc_new = report('  C %+3d:' % (sgn * k), Yn, dn, Jn)
        if (dn['PE'] @ tc_new) @ tprev < 0:
            tc_new = -tc_new
        Y, dY, tc = Yn, dn, tc_new
        saved.append(Yn.copy())
if outnpz:
    np.savez_compressed(outnpz, X=np.array(saved))
print('done (%.0f s)' % (time.time() - t0))
