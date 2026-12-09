"""Referee test (M171 careful review): the bridge at a NON-stationary point, on a jet.

All exact solutions known have a constant frame quotient P, so the lane's convention check sees P' = D(P) only as
"0 = 0" in the components u, v, eta. Here a harmonic polynomial chi of degree 7 at p0 = 0 is solved for (numerically)
such that, for some Taylor polynomials h, w at (1, 0):
    |grad chi(0)| = 1,  (B.grad)^j F (0) = 0 for j = 1..4,
    H - h(F, G) = O(|x|^5),  W - w(F, G) = O(|x|^5)
(F, G, H, W of B = grad chi, as QS/Defs/FieldFunctions.lean). These are the conditions of levels <= 5 at the single
point p0, to the order that a degree-7 potential can carry. Generic solutions are not stationary (P'(0) != 0).
Then the lane's own analyse() (swarm/M171/check/convention_check.py, unchanged; it computes K, Q, g, P, P', the
fourteen constants by the formulas of the four Lean definition files and evaluates the frozen D and rows of
QS/Data/TStar4.lean) is run on this chi.

Expected if the definitions and the frozen field fit: the seven components of P'(0) = D(P(0)) hold although
D(P(0)) != 0. The level-5 rows R1..R3 involve the jets Q^(3)..Q^(6) through D-iterates and need the conditions to a
higher degree than degree 7 allows, so they are reported but not expected to vanish.

Method: damped Gauss-Newton in float64 (column-scaled minimum-norm steps, halved until the residual decreases;
complex-step Jacobian, products by direct index lists) from the axisymmetric field A1 of the lane's check plus a
random perturbation (size eps) of the degree 3..7 harmonic parts; then polishing in mpmath (60 digits) with the
float pseudo-inverse. eps = 1e-6 converges (seeds 1, 2); eps >= 1e-4 stalls far from a solution in this method.
At the end the lane's controls (and eta replaced by -eta, 2 eta inside D and the rows) are rerun on the same jet.
Run: swarm/sw run M171 swarm/M171/review/jet_test.py [seed] [eps]
"""
import sys
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "check"))
import convention_check as cc  # noqa: E402

mp.mp.dps = 60
D = 7
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
EPS = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-6
IDX = np.indices((D + 1,) * 3)
DEG = IDX.sum(0)
MASK = DEG <= D
MONO4 = [(i, j, k) for i in range(5) for j in range(5) for k in range(5) if i + j + k <= 4]
AB4 = [(a, b) for a in range(5) for b in range(5 - a)]

# ---- harmonic basis, degrees 1..7 (exact)
x_, y_, z_ = sp.symbols("x y z")
basis = []
for n in range(1, D + 1):
    monos = [(i, j, n - i - j) for i in range(n + 1) for j in range(n + 1 - i)]
    polys = [x_ ** i * y_ ** j * z_ ** k for i, j, k in monos]
    lap = [sp.Poly(sp.diff(p, x_, 2) + sp.diff(p, y_, 2) + sp.diff(p, z_, 2), x_, y_, z_) for p in polys]
    tgt = sorted({m for L in lap for m in L.monoms()})
    M = sp.Matrix([[L.coeff_monomial(m) for L in lap] for m in tgt]) if tgt else sp.zeros(1, len(monos))
    for v in M.nullspace():
        basis.append({monos[r]: Fraction(int(sp.fraction(v[r])[0]), int(sp.fraction(v[r])[1]))
                      for r in range(len(monos)) if v[r] != 0})
assert len(basis) == sum(2 * n + 1 for n in range(1, D + 1))
basis = [{k: v / max(abs(c) for c in b.values()) for k, v in b.items()} for b in basis]   # max |coefficient| = 1
NP = len(basis)


def dense(dct, dtype=float):
    a = np.zeros((D + 1,) * 3, dtype=dtype)
    for k, v in dct.items():
        if sum(k) <= D:
            a[k] = float(v)
    return a


BAS = [dense(b) for b in basis]
chiA_ser = cc.axisymmetric_chi(Fraction(1, 3), Fraction(1, 2), 0, 0)      # the lane's field A1
CHIA = dense({k: v for k, v in chiA_ser.c.items() if sum(k) >= 1})


_MON = [k for k in np.ndindex(D + 1, D + 1, D + 1) if sum(k) <= D]
_FLAT = {k: n for n, k in enumerate(_MON)}
_PI, _PJ, _PK = [], [], []
for _i, _a in enumerate(_MON):
    for _j, _b in enumerate(_MON):
        if sum(_a) + sum(_b) <= D:
            _PI.append(_i)
            _PJ.append(_j)
            _PK.append(_FLAT[(_a[0] + _b[0], _a[1] + _b[1], _a[2] + _b[2])])
_PI, _PJ, _PK = np.array(_PI), np.array(_PJ), np.array(_PK)
_SEL = tuple(np.array(_MON).T)


def mul(a, b):
    """Truncated product of two polynomials (degree <= D), exact up to rounding (no FFT)."""
    av, bv = a[_SEL], b[_SEL]
    prod = av[_PI] * bv[_PJ]
    out = np.zeros_like(a if np.iscomplexobj(a) or not np.iscomplexobj(b) else b)
    if np.iscomplexobj(prod):
        vals = np.bincount(_PK, weights=prod.real, minlength=len(_MON)) \
            + 1j * np.bincount(_PK, weights=prod.imag, minlength=len(_MON))
        out = out.astype(complex)
    else:
        vals = np.bincount(_PK, weights=prod, minlength=len(_MON))
    out[_SEL] = vals
    return out


def der(a, i):
    out = np.zeros_like(a)
    s_out, s_in, shape = [slice(None)] * 3, [slice(None)] * 3, [1, 1, 1]
    s_out[i], s_in[i], shape[i] = slice(0, D), slice(1, D + 1), D
    out[tuple(s_out)] = a[tuple(s_in)] * np.arange(1, D + 1).reshape(shape)
    return out


def residual(x):
    p, hc, wc = x[:NP], x[NP:NP + 15], x[NP + 15:]
    chi = CHIA + sum(pk * bk for pk, bk in zip(p, BAS))
    B = [der(chi, i) for i in range(3)]
    F = sum(mul(B[i], B[i]) for i in range(3))
    dF = [der(F, i) for i in range(3)]
    G = sum(mul(B[i], dF[i]) for i in range(3))
    dG = [der(G, i) for i in range(3)]
    H = sum(mul(B[i], dG[i]) for i in range(3))
    cr = [mul(dF[1], dG[2]) - mul(dF[2], dG[1]), mul(dF[2], dG[0]) - mul(dF[0], dG[2]),
          mul(dF[0], dG[1]) - mul(dF[1], dG[0])]
    W = sum(mul(cr[i], B[i]) for i in range(3))
    along = lambda f: sum(mul(B[i], der(f, i)) for i in range(3))
    aH = along(H)
    f = F.copy()
    f[0, 0, 0] -= 1
    pw_f, pw_G = [np.zeros_like(F)], [np.zeros_like(F)]
    pw_f[0][0, 0, 0] = 1
    pw_G[0][0, 0, 0] = 1
    for _ in range(4):
        pw_f.append(mul(pw_f[-1], f))
        pw_G.append(mul(pw_G[-1], G))
    hb = sum(c * mul(pw_f[a], pw_G[b]) for c, (a, b) in zip(hc, AB4))
    wb = sum(c * mul(pw_f[a], pw_G[b]) for c, (a, b) in zip(wc, AB4))
    rH = [(H - hb)[m] for m in MONO4]
    rW = [(W - wb)[m] for m in MONO4]
    return np.array([F[0, 0, 0] - 1, G[0, 0, 0], H[0, 0, 0], aH[0, 0, 0], along(aH)[0, 0, 0]] + rH + rW)


def jac(x):
    J = np.zeros((len(residual(x)), len(x)))
    for k in range(len(x)):
        xc = x.astype(complex)
        xc[k] += 1e-30j
        J[:, k] = residual(xc).imag / 1e-30
    return J


rng = np.random.default_rng(SEED)
x = np.zeros(NP + 30)
deg_of = [sum(next(iter(b))) for b in basis]
for k in range(NP):
    if deg_of[k] >= 3:
        x[k] = EPS * rng.standard_normal()
# initial h, w: least squares at fixed chi
J = jac(x)
r = residual(x)
x[NP:] -= np.linalg.lstsq(J[:, NP:], r, rcond=None)[0]
for it in range(60):
    r = residual(x)
    nr = np.max(np.abs(r))
    print(f"float Gauss-Newton {it}: max|r| = {nr:.3e}")
    if nr < 1e-7:
        break
    J = jac(x)
    cn = np.linalg.norm(J, axis=0)
    cn[cn == 0] = 1
    step = np.linalg.lstsq(J / cn, r, rcond=None)[0] / cn         # column-scaled minimum-norm step
    alpha = 1.0
    while alpha > 1e-4 and np.max(np.abs(residual(x - alpha * step))) >= nr:
        alpha /= 2
    x = x - alpha * step
J = jac(x)
sv = np.linalg.svd(J, compute_uv=False)
print(f"Jacobian {J.shape}: rank {np.sum(sv > 1e-9 * sv[0])}, smallest singular values {sv[-3:]}")
Jp = np.linalg.pinv(J)

# ---- polish in mpmath with the lane's dict series (exact polynomial chi of degree 7)
basis_mp = basis


def chi_ser(xm):
    c = {k: mp.mpf(v.numerator) / v.denominator for k, v in chiA_ser.c.items() if 1 <= sum(k) <= D}
    for pk, b in zip(xm[:NP], basis_mp):
        for k, v in b.items():
            c[k] = c.get(k, 0) + pk * (mp.mpf(v.numerator) / v.denominator)
    return cc.Ser(c, D)


def residual_mp(xm):
    chi = chi_ser(xm)
    B = cc.grad(chi)
    F = cc.dot(B, B)
    dF = cc.grad(F)
    G = cc.dot(B, dF)
    dG = cc.grad(G)
    H = cc.dot(B, dG)
    W = cc.dot(cc.cross(dF, dG), B)
    along = lambda f_: cc.dot(B, cc.grad(f_))
    aH = along(H)
    f = F - 1
    hb = None
    wb = None
    for idx, (a, b) in enumerate(AB4):
        t = (f.pw(a) * G.pw(b)).trunc(4)
        hb = t * xm[NP + idx] if hb is None else hb + t * xm[NP + idx]
        wb = t * xm[NP + 15 + idx] if wb is None else wb + t * xm[NP + 15 + idx]
    RH, RW = H - hb, W - wb
    return [F.at0() - 1, G.at0(), H.at0(), aH.at0(), along(aH).at0()] + \
        [RH.c.get(m, 0) for m in MONO4] + [RW.c.get(m, 0) for m in MONO4], chi


xm = [mp.mpf(float(v)) for v in x]
for it in range(6):
    rm, chi = residual_mp(xm)
    nr = max(abs(v) for v in rm)
    print(f"mpmath polish {it}: max|r| = {mp.nstr(nr, 5)}")
    if nr < mp.mpf(10) ** -45:
        break
    step = [mp.fsum(mp.mpf(float(Jp[k, j])) * rm[j] for j in range(len(rm))) for k in range(len(xm))]
    xm = [a - b for a, b in zip(xm, step)]
rm, chi = residual_mp(xm)
print(f"final max|r| = {mp.nstr(max(abs(v) for v in rm), 5)}")

# ---- the lane's analyse() on this chi
tables = cc.load_tables()
B0 = [c.at0() for c in cc.grad(chi)]
rad = [mp.mpf(0), mp.mpf(0), mp.mpf(1)]
pr = sum(a * b for a, b in zip(rad, B0))
e1 = [a - pr * b for a, b in zip(rad, B0)]
ne = mp.sqrt(sum(a * a for a in e1))
e1 = [a / ne for a in e1]
tol = mp.mpf(10) ** (-30)
nm = dict(conv=lambda q: mp.mpf(q.numerator) / q.denominator,
          is_zero=lambda v: (v.size() if isinstance(v, cc.C) else abs(v)) < tol, tables=tables)
cc.analyse(f"jet test: A1 + random harmonic perturbation (seed {SEED}, eps {EPS}), polished; zero means < 1e-30",
           chi, e1, **nm)

# ---- negative controls on this non-stationary jet: each must break P' = D(P) in some component
print("\nnegative controls on this jet (the lane's controls, and eta changed inside D and the rows):")


def p_ok(control=None, eta_fn=None):
    out = []
    orig = cc.table_eval
    if eta_fn is not None:
        def patched(table, z, conv):
            z = list(z)
            z[6] = eta_fn(z[6])
            return orig(table, z, conv)
        cc.table_eval = patched
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        cc.analyse("ctl", chi, e1, control=control, verbose=True, **nm)
    cc.table_eval = orig
    lines = buf.getvalue().splitlines()
    bad = [ln.split("component")[1].split(":")[0].strip() for ln in lines
           if "FAIL" in ln and "P' = D(P)" in ln]
    other = [ln.strip() for ln in lines if "FAIL" in ln and "P' = D(P)" not in ln and "alone" not in ln
             and "row R" not in ln]
    return bad, other


for control in ("frame orientation", "Q conjugate", "delta sign", "W sign", "G derivatives swapped",
                "u, v swapped"):
    bad, other = p_ok(control=control)
    print(f"  {control:25s} P' = D(P) fails in: {', '.join(bad) if bad else 'NONE'}; other failing checks: {len(other)}")
for label, fn in (("-eta", lambda v: -v), ("2 eta", lambda v: v * 2)):
    bad, other = p_ok(eta_fn=fn)
    print(f"  {label:25s} P' = D(P) fails in: {', '.join(bad) if bad else 'NONE'}; other failing checks: {len(other)}")
