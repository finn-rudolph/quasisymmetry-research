"""M36 refine: high-precision refinement (mpmath) of a float stage-L jet from search9.py.
Newton on a square nonsingular subsystem (pivot rows x pivot columns chosen by pivoted QR of the dilation-scaled float
Jacobian; the non-pivot unknowns stay at their float values, which fixes the free directions), with the float LU as
approximate inverse and residuals in mpmath.  At the end ALL equations are evaluated at full precision.
usage: refine.py file.npz index out.json [--L 9] [--dps 70]"""
import sys, json
import numpy as np, mpmath as mp, scipy.linalg as sla
from jetsys import JetSys
src, ix, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
L = int(sys.argv[sys.argv.index('--L') + 1]) if '--L' in sys.argv else 9
mp.mp.dps = int(sys.argv[sys.argv.index('--dps') + 1]) if '--dps' in sys.argv else 70
S = JetSys(L)
X = np.load(src)['X'][ix].copy()
lev, rlev = S.collev, S.rowlev
fix = S.fixed_mask('k'); free = np.nonzero(~fix)[0]
for _ in range(5):
    r = S.residual(X); J = S.jacobian(X)[:, free]
    d, *_ = np.linalg.lstsq(J, -r, rcond=1e-12)
    Xn = X.copy(); Xn[free] += d
    if np.linalg.norm(S.residual(Xn)) < np.linalg.norm(r):
        X = Xn
prof = np.array([np.abs(X[lev == n]).max() for n in range(2, L + 1)])
lam = float(np.exp(np.polyfit(np.arange(2, L + 1) - 1, np.log(prof), 1)[0]))
cs = lam ** (lev[free] - 1.0); rs = lam ** (-(rlev - 1.0))


def scaledJ(Xf):
    return rs[:, None] * S.jacobian(Xf)[:, free] * cs[None, :]


Js = scaledJ(X)
sv = np.linalg.svd(Js, compute_uv=False)
rank = int((sv > 1e-11 * sv[0]).sum())
_, _, piv = sla.qr(Js, pivoting=True, mode='economic')
pc = np.sort(piv[:rank])
_, _, pr = sla.qr(Js[:, pc].T, pivoting=True, mode='economic')
pr = np.sort(pr[:rank])
M = Js[np.ix_(pr, pc)]
print('float jet: |R| %.1e, %d free unknowns, rank %d, nullity %d, cond of the square block %.1e, lam %.2f'
      % (np.linalg.norm(S.residual(X)), len(free), rank, len(free) - rank, np.linalg.cond(M), lam))
lu = sla.lu_factor(M)
lin = [(int(e), int(i), int(c)) for e, i, c in S.lin]
bil = [(int(e), int(a), int(b), int(c)) for e, a, b, c in S.bil]
con = [(int(e), int(c)) for e, c in S.con]


def res_mp(Xm):
    r = [mp.mpf(0)] * S.m
    for e, c in con:
        r[e] += c
    for e, i, c in lin:
        r[e] += c * Xm[i]
    for e, a, b, c in bil:
        r[e] += c * Xm[a] * Xm[b]
    return r


Xm = [mp.mpf(float(v)) for v in X]
cols = free[pc]
for it in range(40):
    r = res_mp(Xm)
    nr = max(abs(v) for v in r)
    print('  it %2d: max |R| over all %d equations = %s' % (it, S.m, mp.nstr(nr, 5)), flush=True)
    if nr < mp.mpf(10) ** (-(mp.mp.dps - 12)):
        break
    rp = [r[int(e)] * mp.mpf(float(rs[int(e)])) for e in pr]
    nrm = max(abs(v) for v in rp)
    if nrm == 0:
        break
    rhs = np.array([float(v / nrm) for v in rp])
    if it % 3 == 2:      # refresh the float Jacobian
        Xf = np.array([float(v) for v in Xm]); lu = sla.lu_factor(scaledJ(Xf)[np.ix_(pr, pc)])
    d = sla.lu_solve(lu, -rhs)
    for j, i in enumerate(cols):
        Xm[int(i)] += nrm * mp.mpf(float(d[j] * cs[pc[j]]))
r = res_mp(Xm)
nr = max(abs(v) for v in r)
P = 2 * Xm[S.ic[(0, 2, 0)]]; T = -Xm[S.ic[(1, 1, 0)]]
u11 = Xm[S.iu[0][(1, 0, 0)]]; u12 = Xm[S.iu[0][(0, 1, 0)]]; u21 = Xm[S.iu[1][(1, 0, 0)]]
W0 = -8 * T + 8 * Xm[S.ic[(0, 1, 2)]]
print('final max |R| = %s at %d digits' % (mp.nstr(nr, 5), mp.mp.dps))
for nm, v in (('P', P), ('T', T), ('u11', u11), ('u12', u12), ('u21', u21), ('W0', W0), ('s2', (u12 + u21) / 2)):
    print('  %-4s = %s' % (nm, mp.nstr(v, 40)))
dig = mp.mp.dps - 8
json.dump({'L': L, 'dps': mp.mp.dps, 'max_residual': mp.nstr(nr, 5),
           'chi': {'%d,%d,%d' % m: mp.nstr(Xm[i], dig) for m, i in S.ic.items()},
           'u': [{'%d,%d,%d' % m: mp.nstr(Xm[i], dig) for m, i in S.iu[c].items()} for c in range(3)]},
          open(out, 'w'), indent=0)
print('written', out)
