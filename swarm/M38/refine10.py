"""M38 refine10: high-precision test of a stage-10 candidate (adapted from M36's refine.py; mpmath).
Input: a run of search.py (npz + index).  The jet (levels <= 9 from the saved kernel coordinates, level 10 by least
squares) is refined by Newton on a square nonsingular subsystem of the 1045 stage-10 equations of M36's JetSys
(pivot rows x pivot columns from pivoted QRs of the dilation-scaled float Jacobian; non-pivot unknowns keep their float
values; float LU as approximate inverse, residuals in mpmath).  At the end ALL 1045 equations are evaluated at full
precision: a true stage-10 jet gives ~ 10^-dps on all of them; a near miss leaves the non-pivot equations at the size
of the true defect.  Printed: max |R| over pivot and non-pivot equations (dilation-weighted), a, G0, W0, |S(0)|.
usage: sw run M38 refine10.py file.npz index [--dps 50] [--out jet.json] [--rtol 1e-9]"""
import gen  # noqa
import sys, json
import numpy as np, mpmath as mp, scipy.linalg as sla
from gen import Gen

src, ix = sys.argv[1], int(sys.argv[2])
mp.mp.dps = int(sys.argv[sys.argv.index('--dps') + 1]) if '--dps' in sys.argv else 50
out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else ''
rtol = float(sys.argv[sys.argv.index('--rtol') + 1]) if '--rtol' in sys.argv else 1e-9
d = np.load(src, allow_pickle=True)
G = Gen(10); S = G.S
aref = float(d['aref'][ix]); G.set_chart(aref if aref > 0 else None)
Xi, q = G.build(np.real(d['P'][ix]))
c10 = np.nonzero(G.lev == 10)[0]; r10 = np.nonzero(G.rlev == 10)[0]
x10, *_ = np.linalg.lstsq(G.jac_full(Xi)[np.ix_(r10, c10)], -G.residual(Xi)[r10], rcond=1e-11)
Xi[c10] = x10
X = G.to_jetsys(Xi)
lev, rlev = S.collev, S.rowlev
fix = np.zeros(S.n, dtype=bool)
for i in (S.ic[(1, 0, 0)], S.ic[(0, 1, 0)], S.ic[(0, 0, 1)], S.iu[1][(0, 0, 0)], S.iu[2][(0, 0, 0)]):
    fix[i] = True
free = np.nonzero(~fix)[0]
prof = np.array([np.abs(X[lev == n]).max() for n in range(2, 11)])
lam = float(np.exp(np.polyfit(np.arange(2, 11) - 1, np.log(prof), 1)[0]))
cs = lam ** (lev[free] - 1.0); rs = lam ** (-(rlev - 1.0))


def scaledJ(Xf):
    return rs[:, None] * S.jacobian(Xf)[:, free] * cs[None, :]


Js = scaledJ(X)
sv = np.linalg.svd(Js, compute_uv=False)
rank = int((sv > rtol * sv[0]).sum())
if '--rank' in sys.argv:
    rank = int(sys.argv[sys.argv.index('--rank') + 1])
print('scaled singular values 900..925 (rel): ' + ' '.join('%.0e' % (v / sv[0]) for v in sv[900:925]))
_, _, piv = sla.qr(Js, pivoting=True, mode='economic')
pc = np.sort(piv[:rank])
_, _, pr = sla.qr(Js[:, pc].T, pivoting=True, mode='economic')
pr = np.sort(pr[:rank])
npr = np.array([e for e in range(S.m) if e not in set(pr.tolist())])
M = Js[np.ix_(pr, pc)]
print('float jet: weighted |R|_max %.1e; %d free unknowns, numerical rank %d (rtol %.0e; sv around the cut: %.1e %.1e | %.1e %.1e), '
      'cond of the square block %.1e, lam %.2f' % (np.abs(S.residual(X) * rs).max(), len(free), rank, rtol, sv[rank - 2] / sv[0], sv[rank - 1] / sv[0],
                                                     sv[rank] / sv[0] if rank < len(sv) else 0, sv[rank + 1] / sv[0] if rank + 1 < len(sv) else 0, np.linalg.cond(M), lam))
lu = sla.lu_factor(M)
lin = [(int(e), int(i), int(c)) for e, i, c in S.lin]
bil = [(int(e), int(a), int(b), int(c)) for e, a, b, c in S.bil if c != 0]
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
wr = [mp.mpf(float(v)) for v in rs]
hist = []
for it in range(60):
    r = res_mp(Xm)
    n_p = max(abs(r[int(e)] * wr[int(e)]) for e in pr)
    n_n = max(abs(r[int(e)] * wr[int(e)]) for e in npr)
    hist.append((n_p, n_n))
    print('  it %2d: weighted max |R|: pivot equations %s, the other %d equations %s' % (it, mp.nstr(n_p, 4), len(npr), mp.nstr(n_n, 4)), flush=True)
    if n_p < mp.mpf(10) ** (-(mp.mp.dps - 12)) or (it > 6 and n_p > hist[-3][0] / 2):
        break
    rp = [r[int(e)] * wr[int(e)] for e in pr]
    nrm = max(abs(v) for v in rp)
    rhs = np.array([float(v / nrm) for v in rp])
    if it % 3 == 2:
        Xf = np.array([float(v) for v in Xm]); lu = sla.lu_factor(scaledJ(Xf)[np.ix_(pr, pc)])
    dlt = sla.lu_solve(lu, -rhs)
    for j, i in enumerate(cols):
        Xm[int(i)] += nrm * mp.mpf(float(dlt[j] * cs[pc[j]]))
a = Xm[S.iu[0][(0, 0, 0)]]
H = [[None] * 3 for _ in range(3)]
E3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
for i in range(3):
    for j in range(3):
        m = tuple(E3[i][k] + E3[j][k] for k in range(3))
        H[i][j] = Xm[S.ic[m]] * (2 if i == j else 1)
H2z = [sum(H[i][k] * H[k][2] for k in range(3)) for i in range(3)]
gF = [2 * H[i][2] for i in range(3)]
gG = [4 * H2z[0] + 4 * Xm[S.ic[(1, 0, 2)]], 4 * H2z[1] + 4 * Xm[S.ic[(0, 1, 2)]]]
W0 = gF[0] * gG[1] - gF[1] * gG[0]
s = Xm[S.iu[0][(1, 0, 0)]]; t = (Xm[S.iu[0][(0, 1, 0)]] + Xm[S.iu[1][(1, 0, 0)]]) / 2
print('final: weighted max |R| pivot %s, non-pivot %s at %d digits' % (mp.nstr(hist[-1][0], 4), mp.nstr(hist[-1][1], 4), mp.mp.dps))
print('  a = %s  G0 = %s  W0 = %s  |S(0)| = %s' % (mp.nstr(a, 20), mp.nstr(2 * H[2][2], 20), mp.nstr(W0, 20), mp.nstr(mp.sqrt(s * s + t * t), 20)))
if out:
    dig = mp.mp.dps - 8
    json.dump({'L': 10, 'dps': mp.mp.dps, 'max_residual_pivot': mp.nstr(hist[-1][0], 5), 'max_residual_other': mp.nstr(hist[-1][1], 5),
               'chi': {'%d,%d,%d' % m: mp.nstr(Xm[i], dig) for m, i in S.ic.items()},
               'u': [{'%d,%d,%d' % m: mp.nstr(Xm[i], dig) for m, i in S.iu[c].items()} for c in range(3)]}, open(out, 'w'), indent=0)
    print('written', out)
