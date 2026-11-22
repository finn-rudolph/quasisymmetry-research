# Last updated 2026-11-22 01:22 by M66 (Claude Fable 5.2)
"""M66 c1: the stage-10 obstruction at M36's REAL stage-9 jets, graded by the z-exponent.

For each jet y (levels <= 9): b = z-type coefficients of Phi_6(y); A = z-type image of the fibre (pooled engine at the
jet's 4-jet, exact rational linear algebra on the rounded data).  Graded residuals
    r_c = dist(b restricted to rows with z-exponent >= c, A restricted to those rows) / |b|,   c = 6, ..., 1
(the functionals supported on rows z^>=c that kill the image see exactly this; r_1 = the full relative residual =
M36's rho_10 in other weights).  Also the six constant functionals [Z^6], [x Z^5], [y Z^5], [x^2 Z^4], [x y Z^4],
[y^2 Z^4] of Phi_6 (signed, relative to |b|), the 2-jet, |S|, W0, det Q, and the control |Phi_5(y)|.
Input: json jets of M36 (`runs/real_jet9_{a,ell}.json`, rounded to DIG=40 digits) or an npz of float64 jets
(`runs/s9_seed2.npz`, `symtype.npz`, `base_a.npz`, `ell.npz`; each float taken as an exact rational).
usage: swarm/sw run M66 swarm/M66/c1_graded.py <file> [max]
"""
import sys
import os
import json
import time
import random
from fractions import Fraction as Fr
from decimal import Decimal, Context
sys.path.insert(0, 'swarm/M66/prior')
sys.path.insert(0, 'swarm/M36')
import general_pooled as gp
import numpy as np

t0 = time.time()
L = 10
DIG = int(os.environ.get('DIG', '40'))


def jets_from(path, nmax):
    if path.endswith('.json'):
        d = json.load(open(path))

        def rat(s_):
            v = Decimal(s_.strip())
            return Fr(0) if v == 0 else Fr(Context(prec=DIG).plus(v))
        chi = {tuple(int(t) for t in k.split(',')): rat(v) for k, v in d['chi'].items()}
        u = [{tuple(int(t) for t in k.split(',')): rat(v) for k, v in w.items()} for w in d['u']]
        yield os.path.basename(path), chi, u
        return
    from jetsys import JetSys
    S = JetSys(9)
    X = np.load(path)['X']
    for r in range(min(len(X), nmax)):
        chi, u = {}, [{}, {}, {}]
        for i, col in enumerate(S.cols):
            v = X[r, i]
            if isinstance(v, complex) or v == 0:
                continue
            if col[0] == 'chi':
                chi[tuple(col[-1])] = Fr(float(v))
            else:
                u[col[1]][tuple(col[-1])] = Fr(float(v))
        yield '%s[%d]' % (os.path.basename(path), r), chi, u


def normalise(chi, u):
    """dilation to chi_xz = 1 (kappa = 1); the jets of M36 already have B0 = u0 = e_z, chi_yz = 0"""
    k = chi.get((1, 0, 1), Fr(0))
    assert k != 0
    lam = 1 / k
    chi = {m: c * lam ** (sum(m) - 1) for m, c in chi.items()}
    u = [{m: c * lam ** sum(m) for m, c in w.items()} for w in u]
    return {m: c for m, c in chi.items() if c}, [{m: c for m, c in w.items() if c} for w in u]


allrows = gp.monos(L - 4)
zt = [i for i, m in enumerate(allrows) if m[2] >= 1]
ztm = [allrows[i] for i in zt]
lin = gp.Lin('exact')
path = sys.argv[1]
nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 6
print('# file %s; columns: name | P h u11 u12 u21 | |S| W0 detQ | |Phi_5|/|b| | r6 r5 r4 r3 r2 r1 | [Z^6] [xZ^5] [yZ^5] '
      '[x^2Z^4] [xyZ^4] [y^2Z^4] (relative to |b|) | fibre rank' % path)
for name, chi, u in jets_from(path, nmax):
    try:
        chi, u = normalise(chi, u)
        P = -2 * chi.get((2, 0, 0), Fr(0))
        h = chi.get((1, 1, 0), Fr(0))
        j2 = (P, h, u[0].get((1, 0, 0), Fr(0)), u[0].get((0, 1, 0), Fr(0)), u[1].get((1, 0, 0), Fr(0)))
        # snap the 2-jet part of the target to exact normal form (float jets satisfy it to round-off only)
        tchi = {m: c for m, c in chi.items() if sum(m) <= 4}
        tu = [{m: c for m, c in w.items() if sum(m) <= 3} for w in u]
        import io
        import contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            bchi, bu = gp.background(j2, random.Random(1), 0, target=(tchi, tu))
        lv = [L - 3, L - 2, L - 1]
        unk = [e for k in lv for e in gp.unknowns(k)]
        B = gp.pgrad(bchi)
        F = gp.pdot(B, B)
        gF = gp.pgrad(F)
        bcols, pcols = [], []
        for e in unk:
            f, w = gp.unit(e)
            bcols.append(gp.rows(gp.linres(bchi, bu, f, w), lv))
            b_ = gp.pgrad(f)
            raw = gp.padd(gp.pdot(w, gF), gp.pdot(bu, gp.pgrad(gp.psc(2, gp.pdot(B, b_)))))
            pcols.append(gp.degpart(gp.plap(gp.degpart(raw, L - 2)), L - 4))
        bkeys = sorted(set().union(*[set(c) for c in bcols]))
        K = lin.kernel(lin.mat(bcols, bkeys))
        img = lin.sub_rows(lin.mat(pcols, allrows) * K, zt)
        rk = img.rank()
        A = np.array([[float(Fr(str(img[i, j]))) for j in range(img.ncols())] for i in range(img.nrows())])
        # the jet's own Phi_5 (control) and Phi_6
        fB = gp.pgrad(chi)
        full = gp.pdot(u, gp.pgrad(gp.pdot(fB, fB)))
        phi6 = gp.degpart(gp.plap(gp.degpart(full, 8)), 6)
        phi5 = gp.degpart(gp.plap(gp.degpart(full, 7)), 5)
        b = np.array([float(phi6.get(m, 0)) for m in ztm])
        nb = np.linalg.norm(b)
        c5 = max([abs(float(c)) for c in phi5.values()] + [0.0]) / nb      # |Phi_5| relative to |Phi_6| (z-type)
        rs = []
        for c in range(6, 0, -1):
            idx = [i for i, m in enumerate(ztm) if m[2] >= c]
            Ac, bc = A[idx], b[idx]
            # exact rank of the projected image decides the number of singular vectors kept
            rkc = lin.sub_rows(img, idx).rank()
            if rkc == 0:
                rs.append(np.linalg.norm(bc) / nb)
                continue
            U_, s_, Vt = np.linalg.svd(Ac, full_matrices=False)
            U_ = U_[:, :rkc]
            rs.append(np.linalg.norm(bc - U_ @ (U_.T @ bc)) / nb)
        cf = [float(phi6.get(m, 0)) / nb for m in ((0, 0, 6), (1, 0, 5), (0, 1, 5), (2, 0, 4), (1, 1, 4), (0, 2, 4))]
        s2 = (j2[3] + j2[4]) / 2
        Sn = float((j2[2] ** 2 + s2 ** 2)) ** 0.5
        W0 = float(4 * (h - j2[3]))
        # det Q = -(T + u12)(T + u21) - (P + u11)^2 with T = -h
        dQ = float(-(-h + j2[3]) * (-h + j2[4]) - (P + j2[2]) ** 2)
        print('%s | %s | %.3g %.3g %.3g | %.1e | %s | %s | %d' % (
            name, ' '.join('%.4f' % float(v) for v in j2), Sn, W0, dQ, c5, ' '.join('%.2e' % r for r in rs),
            ' '.join('%+.2e' % v for v in cf), rk), flush=True)
    except AssertionError as e:
        print('%s | skipped: %s' % (name, str(e)[:80]), flush=True)
print('# done (%.0fs)' % (time.time() - t0))
