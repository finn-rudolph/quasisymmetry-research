"""M18: high-precision refinement of an invariant (stellarator-symmetric) jet of the vacuum witness system.

Exact-rational assembly of the bilinear system (as X3's SparseStage, but with an exact Fraction harmonic basis by
M16's recursion), restricted to the invariant unknowns and equations; residual in mpmath (dps digits); chord steps
z <- z - P F(z), P = float64 min-norm pseudo-inverse (apolar scaling) at the starting point.  Converging residuals
(geometric decrease to ~10^-dps) are evidence of a true zero nearby (not a certificate).  Reports the raw max residual
over ALL rows (the anti-invariant rows vanish identically on invariant jets) and the strain / G / cross diagnostics
at the refined point (float).
usage: mp_refine.py jet.npy L [dps] [iters]"""
import sys, os, json
from fractions import Fraction
import numpy as np
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; sys.argv = sys.argv[:1]
from inv_cont import masks, apolar, diagnostics
from vj import Stage

f, L = args[0], int(args[1])
dps = int(args[2]) if len(args) > 2 else 60
iters = int(args[3]) if len(args) > 3 else 25
mp.mp.dps = dps
S = Stage(L, None); R = S.R
cm, rm = masks(S)

# exact harmonic basis (free monomials with z-exponent <= 1), M16's recursion in Fractions
H, hdeg, free = R.harmonic_basis()
nf = len(free)
Hx = [dict() for _ in range(nf)]
for c, m in enumerate(free):
    Hx[c][m] = Fraction(1)
for m in R.mons:                       # increasing total degree: dependencies come first
    a_, b_, c_ = m
    if c_ < 2:
        continue
    for col in range(nf):
        v = Fraction(0)
        for (aa, bb, fac) in ((a_ + 2, b_, (a_ + 2) * (a_ + 1)), (a_, b_ + 2, (b_ + 2) * (b_ + 1))):
            mm = (aa, bb, c_ - 2)
            if mm in Hx[col]:
                v -= fac * Hx[col][mm]
        if v:
            Hx[col][m] = v / (c_ * (c_ - 1))
# consistency with M16's float basis
err = max(abs(float(Hx[c].get(m, 0)) - H[R.idx[m], c]) for c in range(nf) for m in R.mons if sum(m) <= L)
print(f"exact harmonic basis vs M16 float: max diff {err:.1e}", flush=True)

rows = {r: i for i, r in enumerate(S.rows)}
terms = {}
linear = []


def term(row, c, u, v):
    if v:
        key = (row, c, u); terms[key] = terms.get(key, Fraction(0)) + v


for comp in range(3):
    for uc in S.u_cols[comp]:
        m = R.mons[S.cols[uc][3]]
        if m[comp]:
            n = list(m); n[comp] -= 1
            row = rows.get(('div', sum(m) + 1, 0, R.idx[tuple(n)]))
            if row is not None:
                linear.append((row, uc, Fraction(m[comp])))
for cc in S.chi_cols:
    hc = S.cols[cc][2]
    for m, h in Hx[hc].items():
        for comp in range(3):
            if not m[comp]:
                continue
            bm = list(m); bm[comp] -= 1; bv = h * m[comp]
            for uc in S.u_cols[comp]:
                um = R.mons[S.cols[uc][3]]
                dm = tuple(bm[j] + um[j] for j in range(3)); lev = sum(dm) + 1
                if lev <= L:
                    term(rows[('dot', lev, 0, R.idx[dm])], cc, uc, bv)
            for adv in range(3):
                if bm[adv]:
                    hm = bm.copy(); hm[adv] -= 1
                    for uc in S.u_cols[adv]:
                        um = R.mons[S.cols[uc][3]]
                        dm = tuple(hm[j] + um[j] for j in range(3)); lev = sum(dm) + 2
                        if lev <= L:
                            term(rows[('br', lev, comp, R.idx[dm])], cc, uc, bv * bm[adv])
            for target in range(3):
                for uc in S.u_cols[target]:
                    um = list(R.mons[S.cols[uc][3]])
                    if not um[comp]:
                        continue
                    uv = um[comp]; um[comp] -= 1
                    dm = tuple(bm[j] + um[j] for j in range(3)); lev = sum(dm) + 2
                    if lev <= L:
                        term(rows[('br', lev, target, R.idx[dm])], cc, uc, -bv * uv)
terms = {k: v for k, v in terms.items() if v}
print(f"{len(terms)} bilinear terms, {len(linear)} linear terms", flush=True)

X0 = np.load(f)
# float check of the exact assembly against M16's residual
def resid_float(X):
    F = np.zeros(S.neq)
    for (r, c, u), v in terms.items():
        F[r] += float(v) * X[c] * X[u]
    for r, u, v in linear:
        F[r] += float(v) * X[u]
    F[0] -= 1
    return F
d = np.abs(resid_float(X0) - S.residual(X0)).max()
print(f"exact assembly vs M16 residual (float): max diff {d:.1e}", flush=True)

T = [(r, c, u, mp.mpf(v.numerator) / v.denominator) for (r, c, u), v in terms.items()]
Lin = [(r, u, mp.mpf(v.numerator) / v.denominator) for r, u, v in linear]


def resid_mp(Z):
    F = [mp.mpf(0)] * S.neq
    for r, c, u, v in T:
        F[r] += v * Z[c] * Z[u]
    for r, u, v in Lin:
        F[r] += v * Z[u]
    F[0] -= 1
    return F


cs, rs = apolar(S)
J = S.jacobian(X0)[np.ix_(rm, cm)]
Js = (rs[rm][:, None] * J) * cs[cm][None, :]
U, s, Vt = np.linalg.svd(Js, full_matrices=False)
k = int((s > 1e-12 * s[0]).sum())
Pinv = Vt[:k].T @ np.diag(1 / s[:k]) @ U[:, :k].T          # scaled pseudo-inverse
Z = [mp.mpf(float(x)) for x in X0]
idx_c = np.nonzero(cm)[0]; idx_r = np.nonzero(rm)[0]
hist = []
for it in range(iters):
    F = resid_mp(Z)
    nall = max(abs(x) for x in F)
    hist.append(float(mp.log10(nall)) if nall > 0 else -999)
    print(f"  it {it}: max raw residual (all rows) 10^{hist[-1]:.1f}", flush=True)
    if nall < mp.mpf(10) ** (-(dps - 8)):
        break
    Fr = np.array([float(F[i] * mp.mpf(rs[i])) for i in idx_r])
    scale = max(np.abs(Fr).max(), 1e-300)
    d = -(Pinv @ (Fr / scale)) * scale
    for j, i in enumerate(idx_c):
        Z[i] += mp.mpf(float(cs[i] * d[j]))
Xr = np.array([float(z) for z in Z])
dg = diagnostics(S, Xr, cm, rm)
print(f"refined: sigma {dg['sigma']:.4f}, G0 {dg['G0']:.1e}, |dF x dG| {dg['FxG']:.4f}, dim T Z_inv {dg['dim_inv_tangent']}, "
      f"|X - X0| {np.abs(Xr - X0).max():.1e}", flush=True)
out = dict(file=f, L=L, dps=dps, log10_residual_history=hist, diagnostics=dg,
           X=[mp.nstr(z, dps) for z in Z])
json.dump(out, open(f.replace('.npy', f'_mp{dps}.json'), 'w'))
