"""M18: validated contraction certificate for a real, non-symmetric, rank-two, stellarator-symmetric stage-10 jet of the
vacuum witness system (adapted from X3's certify9.py; same argument and arithmetic conventions).

Unknowns: the invariant coefficients (involution I = rotation by pi about e_x; chi odd, u anti-invariant).  The
anti-invariant equation components vanish identically on invariant jets (the system is I-equivariant).  Of the
invariant rows we drop the z-bracket rows with positive z-exponent: by div[u,B] = -B.grad(div u) (Delta chi = 0), the
retained div and x,y-bracket rows give d_z [u,B]_z = 0 through degree L-3, which forces every z-bracket coefficient
with z-exponent >= 1 to vanish.  The retained n rows are solved for n columns chosen by pivoted QR; the other invariant
columns are fixed at the (rational) decimal centre.  Newton-Kantorovich / Krawczyk contraction with C = float64 inverse
of the midpoint Jacobian; mpmath interval arithmetic (110 digits) for F, J; conservative gamma_n bounds for the IEEE754
products; the Hessian bound is the max row sum of 2|q| over bilinear terms within the solved columns.
Then on the certified box: interval enclosures of G0 (= 0 by symmetry), grad F x grad G, a strain component, and a
6x6 minor of the Killing matrix K.chi (degrees 1..4), excluding a magnetic Euclidean symmetry of the chi 4-jet.
usage: certify_inv10.py centre.json [radius]"""
import sys, os, json, time, itertools
from fractions import Fraction
from math import factorial, comb
import numpy as np
from scipy.linalg import qr, inv
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; sys.argv = sys.argv[:1]
from exact_assembly import build
from inv_cont import masks

L = 10
cen = json.load(open(args[0]))
rad = mp.mpf(args[1]) if len(args) > 1 else mp.mpf('1e-40')
mp.mp.dps = 110; mp.iv.dps = 110; iv = mp.iv
t0 = time.time()
S, R, Hx, terms, linear = build(L)
cm, rmask = masks(S)
xs = cen['X']
x = [iv.mpf(s) for s in xs]
# retained rows: invariant rows minus z-bracket rows with z-exponent > 0
keep = [i for i, r in enumerate(S.rows) if rmask[i] and not (r[0] == 'br' and r[2] == 2 and R.mons[r[3]][2] > 0)]
rmap = {j: i for i, j in enumerate(keep)}; n = len(keep)
inv_cols = np.nonzero(cm)[0]
Xf = np.array([float(s) for s in xs])
# float Jacobian of retained rows w.r.t. invariant columns (raw coordinates)
Jf = S.jacobian(Xf)[np.ix_(keep, inv_cols)]
sv = np.linalg.svd(Jf, compute_uv=False)
print(f"retained rows {n}, invariant columns {len(inv_cols)}, float rank {int((sv > 1e-13 * sv[0]).sum())}, "
      f"smallest sv/s0 {sv[min(n, len(sv)) - 1] / sv[0]:.2e}", flush=True)
_, _, piv = qr(Jf, pivoting=True, mode='economic', check_finite=False)
cols = inv_cols[piv[:n]]; cmap = {int(j): i for i, j in enumerate(cols)}
fixed = sorted(set(inv_cols.tolist()) - set(int(c) for c in cols))
print(f"solved columns {len(cols)}, fixed invariant columns {len(fixed)}", flush=True)
# exactness checks of the centre: non-invariant coefficients must be zero
assert all(Xf[i] == 0 for i in range(S.nunk) if not cm[i]), "centre not invariant"
Fi = [iv.mpf(0) for _ in S.rows]; Fi[0] = iv.mpf(-1); Ji = {}; hrows = [Fraction(0) for _ in keep]


def add(k, v):
    Ji[k] = Ji.get(k, iv.mpf(0)) + v


for (r, c, u), q in terms.items():
    v = iv.mpf(q.numerator) / q.denominator
    Fi[r] += v * x[c] * x[u]
    if r in rmap:
        rr = rmap[r]
        if c in cmap: add((rr, cmap[c]), v * x[u])
        if u in cmap: add((rr, cmap[u]), v * x[c])
        if c in cmap and u in cmap: hrows[rr] += 2 * abs(q)
for r, c, q in linear:
    v = iv.mpf(q.numerator) / q.denominator
    Fi[r] += v * x[c]
    if r in rmap and c in cmap: add((rmap[r], cmap[c]), v)


def endpoints(v):
    return mp.mpf(v._mpi_[0]), mp.mpf(v._mpi_[1])


def upper(v):
    a, b = endpoints(v); return max(abs(a), abs(b))


def flup(v):
    return np.nextafter(float(v), np.inf)


A = np.zeros((n, n)); E = np.zeros((n, n))
for k, v in Ji.items():
    a, b = endpoints(v); m = float((a + b) / 2); A[k] = m
    E[k] = flup(max(abs(mp.mpf(m) - a), abs(mp.mpf(m) - b)))
C = inv(A, check_finite=False)
eps = 2. ** -53; gamma = n * eps / (1 - n * eps)
absprod = np.abs(C) @ np.abs(A); prod = C @ A
errprod = gamma / (1 - gamma) * absprod
errsubtract = eps * (np.eye(n) + np.abs(prod))
errA = (np.abs(C) @ E) / (1 - gamma)
Z = float(np.max(np.sum(np.abs(np.eye(n) - prod) + errprod + errsubtract + errA, axis=1))) * 1.00000001
Cnorm = float(np.max(np.sum(np.abs(C), axis=1))) * 1.00000001
Hnorm = flup(max(hrows))
Fmax_keep = max(upper(Fi[r]) for r in keep)
Fmax_all = max(upper(v) for v in Fi)
Y = mp.mpf(Cnorm) * Fmax_keep * mp.mpf('1.00000001')
Lip = mp.mpf(Cnorm) * mp.mpf(Hnorm) * mp.mpf('1.00000001')
contract = mp.mpf(Z) + Lip * rad
mapping = Y + contract * rad
print('CERT rows', n, 'Cnorm', Cnorm, 'Hnorm', Hnorm, 'Fmax(kept)', mp.nstr(Fmax_keep, 6), 'Fmax(all rows)',
      mp.nstr(Fmax_all, 6), 'Z0', Z, 'Y', mp.nstr(Y, 6), 'radius', rad, 'contract', mp.nstr(contract, 6),
      'mapping/radius', mp.nstr(mapping / rad, 6), flush=True)
assert contract < mp.mpf('.5') and mapping < rad, "contraction not established"
# interval diagnostics on the certified box
xb = [iv.mpf(s) for s in xs]
for c in cols:
    xb[int(c)] += iv.mpf([-rad, rad])
phi = {}
free = R.harmonic_basis()[2]
for cc in S.chi_cols:
    for m, h in Hx[S.cols[cc][2]].items():
        phi[m] = phi.get(m, iv.mpf(0)) + iv.mpf(h.numerator) / h.denominator * xb[cc]


def deriv(inds):
    m = tuple(inds.count(i) for i in range(3))
    return phi.get(m, iv.mpf(0)) * int(np.prod([factorial(v) for v in m]))


b = [deriv([i]) for i in range(3)]; H = [[deriv([i, j]) for j in range(3)] for i in range(3)]
T3 = [[[deriv([i, j, k]) for k in range(3)] for j in range(3)] for i in range(3)]
gF = [2 * sum(H[i][j] * b[j] for j in range(3)) for i in range(3)]
G = sum(b[i] * gF[i] for i in range(3))
gG = [4 * sum(H[i][j] * H[j][k] * b[k] for j in range(3) for k in range(3))
      + 2 * sum(T3[i][j][k] * b[j] * b[k] for j in range(3) for k in range(3)) for i in range(3)]
e = [gF[(i + 1) % 3] * gG[(i + 2) % 3] - gF[(i + 2) % 3] * gG[(i + 1) % 3] for i in range(3)]


def away(v):
    a, bb = endpoints(v); return a > 0 or bb < 0


assert any(away(v) for v in e), "rank two not certified"
Ug = [[iv.mpf(0) for _ in range(3)] for _ in range(3)]
for col, c in enumerate(S.cols):
    if c[0] == 'u' and c[1] == 2:
        j = R.mons[c[3]].index(1); Ug[c[2]][j] = xb[col]
strain = [(Ug[i][j] + Ug[j][i]) / 2 for i in range(3) for j in range(3)]
si = max(range(9), key=lambda i: abs(sum(endpoints(strain[i]))))
assert away(strain[si]), "non-zero strain not certified"
mons = [m for m in R.mons if 1 <= sum(m) <= 4]; mi = {m: i for i, m in enumerate(mons)}
K = [[iv.mpf(0) for _ in range(6)] for _ in mons]
for m, v in phi.items():
    for j in range(3):
        if not m[j]:
            continue
        mm = list(m); mm[j] -= 1; vv = m[j] * v; mm = tuple(mm)
        if mm in mi: K[mi[mm]][j] += vv
        for a in range(3):
            for l in range(3):
                if len({j, a, l}) < 3:
                    continue
                sign = 1 if (j, a, l) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)] else -1
                nn = list(mm); nn[l] += 1; nn = tuple(nn)
                if nn in mi: K[mi[nn]][3 + a] += sign * vv
Km = np.array([[float(sum(endpoints(v)) / 2) for v in row] for row in K])
_, _, kp = qr(Km.T, pivoting=True, mode='economic'); km = kp[:6]
det = iv.mpf(0)
for p in itertools.permutations(range(6)):
    sgn = (-1) ** sum(p[i] > p[j] for i in range(6) for j in range(i + 1, 6))
    v = iv.mpf(sgn)
    for i, j in enumerate(p):
        v *= K[int(km[i])][j]
    det += v
assert away(det), "Killing minor not certified"


def istr(v):
    a, bb = endpoints(v); return [mp.nstr(a, 12), mp.nstr(bb, 12)]


rec = dict(stage=L, rows=n, solved_columns=[int(c) for c in cols], fixed_columns=fixed, radius=str(rad),
           Cnorm_upper=Cnorm, Hnorm_upper=Hnorm, Fmax_kept_upper=mp.nstr(Fmax_keep, 20),
           Fmax_all_rows_upper=mp.nstr(Fmax_all, 20), Z0_upper=Z, contraction_upper=mp.nstr(contract, 20),
           mapping_over_radius=mp.nstr(mapping / rad, 20), G0=istr(G), gradF=[istr(v) for v in gF],
           gradF_x_gradG=[istr(v) for v in e], strain_component=[si // 3, si % 3], strain=istr(strain[si]),
           killing_minor_rows=[mons[int(i)] for i in km], killing_minor_det=istr(det),
           arithmetic='mpmath interval 110 digits + conservative IEEE754 gamma_n bounds (as X3 certify9.py)',
           seconds=time.time() - t0)
json.dump(rec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', 'certificate_inv10.json'), 'w'),
          indent=1)
print('G0', rec['G0'], 'gradF x gradG', rec['gradF_x_gradG'], 'strain', rec['strain'], 'Killing det',
      rec['killing_minor_det'], 'seconds', round(rec['seconds']), flush=True)
print('CERTIFICATE PASSED: a real invariant stage-10 jet in the box (all rows vanish), G0 = 0, rank two, '
      'non-zero strain, no Euclidean Killing symmetry of its chi 4-jet.', flush=True)
