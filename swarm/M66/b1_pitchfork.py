# Last updated 2026-11-22 02:09 by M66 (Claude Fable 5.2)
"""M66 b1: is there a real branch of NON-invariant stage-9 jets leaving the invariant family along H = {det M = 0}?

Float64, M36's tools (`swarm/M36/jetlib.py`: Gauss-Newton on the 706-coefficient system, dilation-scaled SVD).
1. Start at a real invariant stage-9 jet with strain of `swarm/M36/runs/symtype.npz` (index K).
2. Walk inside the invariant family (P = u11 = 0, even steps only) along a straight direction of (T, u12, u21) and
   record s_odd = the 12th smallest singular value of the scaled ODD block of the full Jacobian (11 odd fibre
   directions are always null; a 12th null vector is a point of H).
3. Refine a minimum of s_odd by bisection of the step; n = its right singular vector.
4. From y_H + t n, with P held at its perturbed value (so that invariant jets are excluded), Gauss-Newton on all
   stage-9 equations; report the residual, the odd part, the 2-jet, nullity and parameter rank of the limit.
usage: swarm/sw run M66 swarm/M66/b1_pitchfork.py K dirseed [nsteps] [h]
"""
import sys
sys.path.insert(0, 'swarm/M36')
import jetsys  # noqa
import numpy as np
from jetlib import Solver, PARNAMES

K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
dseed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
nsteps = int(sys.argv[3]) if len(sys.argv) > 3 else 40
h0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
X = np.load('swarm/M36/runs/symtype.npz')['X'][K].copy()
svf = Solver(9, 'k')
svs = Solver(9, 'k', fixpar={'P': 0.0, 'u11': 0.0})
odd = svf.odd
X[odd] = 0.0
X, f, it, st = svs.gn_stage(X, 9, maxit=30)
X[odd] = 0.0
q0 = svf.second_jet(X)
print('start: symtype[%d], residual %.1e, T %+.4f u12 %+.4f u21 %+.4f s2 %+.4f W0 %+.4f, max|X| %.1e'
      % (K, np.linalg.norm(svs.res(X)), q0['T'], q0['u12'], q0['u21'], q0['s2'], q0['W0'], np.abs(X).max()), flush=True)
# row parity from the block structure at an invariant jet
J = svf.jac(X)
oddrow = np.abs(J[:, odd]).sum(axis=1) > 0
evenrow = np.abs(J[:, ~odd]).sum(axis=1) > 0
assert not np.any(oddrow & evenrow), 'Jacobian not block diagonal at the invariant jet'
freemask = np.zeros(svf.S.n, bool)
freemask[svf.free] = True
oc = np.nonzero(odd & freemask)[0]
orow = np.nonzero(oddrow)[0]
print('odd block: %d rows x %d unknowns' % (len(orow), len(oc)), flush=True)


def s_odd(X, want_vec=False):
    lam = svf.dilation(X)
    cs = lam ** (svf.lev[oc] - 1.0)
    rs = lam ** (-(svf.rlev_ext[orow] - 1.0))
    A = rs[:, None] * svf.jac(X)[np.ix_(orow, oc)] * cs[None, :]
    U, s, Vh = np.linalg.svd(A)
    s = np.concatenate([s, np.zeros(len(oc) - len(s))])
    if want_vec:
        v = Vh[len(oc) - 12].conj() * cs          # 12th smallest
        return s[-12] / s[0], s[-11] / s[0], s[-13] / s[0], v
    return s[-12] / s[0], s[-11] / s[0], s[-13] / s[0]


# continuation inside the invariant family at prescribed (T, u12, u21): corrector = Gauss-Newton on the EVEN
# equations in the even non-parameter unknowns (min-norm least squares; the 12 even fibre directions are its kernel)
par_cols = [svf.par_idx[nm] for nm in ('T', 'u12', 'u21')]
ec = np.array([i for i in svf.free if not odd[i] and i not in par_cols and i not in svf.par_all['P'] and i not in svf.par_all['u11']])
erow = np.nonzero(evenrow)[0]
rng = np.random.default_rng(dseed)
dq = rng.normal(size=3)
dq /= np.linalg.norm(dq)
sgn = np.array([1.0, 1.0, 1.0])


def correct(Xn, maxit=25):
    lam = svf.dilation(Xn)
    cs = lam ** (svf.lev[ec] - 1.0)
    rs = lam ** (-(svf.rlev_ext[erow] - 1.0))
    f = np.inf
    for it in range(maxit):
        r = svf.res(Xn)[erow]
        f = np.linalg.norm(rs * r)
        if f < 1e-13:
            break
        Je = rs[:, None] * svf.jac(Xn)[np.ix_(erow, ec)] * cs[None, :]
        d, *_ = np.linalg.lstsq(Je, -rs * r, rcond=1e-12)
        Xt = Xn.copy()
        Xt[ec] += cs * d
        ft = np.linalg.norm(rs * svf.res(Xt)[erow])
        if not np.isfinite(ft) or ft > 2 * f:
            return Xn, np.inf
        Xn = Xt
    return Xn, np.linalg.norm(svf.res(Xn))


def step(X, hh):
    Xn = X.copy()
    # T = -chi_xy coefficient: the stored unknown is chi_(1,1,0) = -T
    Xn[svf.par_idx['T']] += -hh * dq[0]
    Xn[svf.par_idx['u12']] += hh * dq[1]
    Xn[svf.par_idx['u21']] += hh * dq[2]
    return correct(Xn)


path = [(0.0, X.copy()) + s_odd(X)]
tau = 0.0
print('direction (dT, du12, du21) = %s' % np.round(dq, 3))
print('tau %.4f: s12 %.2e (s11 %.1e, s13 %.1e)' % ((tau,) + path[-1][2:]))
hh = h0
k = 0
while k < nsteps and hh > 1e-5:
    Xn, f = step(path[-1][1], hh)
    if f > 1e-9 or not np.isfinite(f) or np.abs(Xn).max() > 1e7:
        hh /= 2
        continue
    k += 1
    tau += hh
    path.append((tau, Xn) + s_odd(Xn))
    q = svf.second_jet(Xn)
    print('tau %.4f: s12 %.2e (s11 %.1e, s13 %.1e)  T %+.4f u12 %+.4f u21 %+.4f  max|X| %.1e res %.0e'
          % (tau, path[-1][2], path[-1][3], path[-1][4], q['T'], q['u12'], q['u21'], np.abs(Xn).max(), f), flush=True)
    hh = min(h0, hh * 1.5)
h0 = None
# local minima of s12 along the path
s12 = np.array([p[2] for p in path])
cands = [i for i in range(1, len(path) - 1) if s12[i] < s12[i - 1] and s12[i] < s12[i + 1]]
print('local minima of s12 at steps %s: %s' % (cands, ['%.1e' % s12[i] for i in cands]))
found = None
for i in cands:
    # golden-section refinement between path[i-1] and path[i+1] by re-stepping from path[i-1]
    a, b = 0.0, path[i + 1][0] - path[i - 1][0]
    Xa = path[i - 1][1]
    best = (s12[i], path[i][1])
    for itn in range(40):
        m1, m2 = a + 0.382 * (b - a), a + 0.618 * (b - a)
        X1, f1 = step(Xa, m1)
        X2, f2 = step(Xa, m2)
        v1, v2 = s_odd(X1)[0], s_odd(X2)[0]
        if v1 < v2:
            b = m2
            if v1 < best[0]:
                best = (v1, X1)
        else:
            a = m1
            if v2 < best[0]:
                best = (v2, X2)
        if b - a < 1e-10:
            break
    print('   refined minimum near step %d: s12 = %.2e' % (i, best[0]), flush=True)
    # a point of H: the 12th singular value far below the 13th (an absolute threshold accepted a non-zero minimum once)
    if best[0] < 1e-4 * s_odd(best[1])[2] and found is None:
        found = best[1]
if found is None:
    print('no point of H located on this path')
    sys.exit(0)
XH = found
s12v, s11v, s13v, n = s_odd(XH, want_vec=True)
q = svf.second_jet(XH)
print('H point: s12 %.2e, s11 %.1e, s13 %.1e; 2-jet T %+.5f u12 %+.5f u21 %+.5f; s2 %+.4f W0 %+.4f; max|X| %.1e'
      % (s12v, s11v, s13v, q['T'], q['u12'], q['u21'], q['s2'], q['W0'], np.abs(XH).max()))
nfull = np.zeros(svf.S.n)
nfull[oc] = n
iP, iu = svf.par_idx['P'], svf.par_idx['u11']
print('kernel vector: (dP, du11) = (%.3e, %.3e) (unit vector in scaled odd coordinates)' % (nfull[iP], nfull[iu]))
np.savez_compressed('swarm/M66/runs/b1_H_K%d_d%d.npz' % (K, dseed), X=np.array([XH]), n=nfull)
out = []
for t in (3e-2, 1e-2, 3e-3, -1e-2):
    Xt = XH + t * nfull / max(abs(nfull[iP]), abs(nfull[iu]), 1e-12)        # normalise the larger of dP, du11 to t
    pin = 'P' if abs(nfull[iP]) >= abs(nfull[iu]) else 'u11'
    svp = Solver(9, 'k', fixpar={pin: float(Xt[svf.par_idx[pin]])})
    Xb, f, it, st = svp.gn_stage(Xt, 9, maxit=200)
    Xb = svp.polish(Xb, 3)
    f = np.linalg.norm(svp.res(Xb))
    qq = svf.second_jet(Xb)
    oddn = np.linalg.norm(Xb[odd & (svf.lev <= 6)]) / np.linalg.norm(Xb[svf.lev <= 6])
    null, N, gap = svf.tangent(Xb)
    pr, svp_ = svf.par_rank(Xb, N)
    dist = np.linalg.norm((Xb - XH)[svf.lev <= 6]) / np.linalg.norm(XH[svf.lev <= 6])
    print('t = %+.0e (%s pinned): residual %.1e (%s, %d it); P %+.5f u11 %+.5f T %+.5f u12 %+.5f u21 %+.5f; odd part of '
          'the 6-jet %.2e; nullity %d (gap %.0e), parameter rank %d; distance from the H point %.2e'
          % (t, pin, f, st, it, qq['P'], qq['u11'], qq['T'], qq['u12'], qq['u21'], oddn, null, gap, pr, dist), flush=True)
    if f < 1e-9:
        out.append(Xb)
if out:
    np.savez_compressed('swarm/M66/runs/b1_branch_K%d_d%d.npz' % (K, dseed), X=np.array(out))
