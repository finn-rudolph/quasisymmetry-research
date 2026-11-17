"""M36 cert9: interval (Krawczyk) certificate that a REAL stage-9 jet exists near the stored 62-digit jet.

Square system G(y) = 0 in 680 of the 706 free coefficients (the other 26 are frozen at their stored values):
  (a) for every level n = 2..9 a set R_n of rows of the level-n linear system A_n x_n + b_n(lower levels) = 0 with
      rank A_n[R_n] = rank A_n (checked EXACTLY over Z with python-flint)   [624 bilinear equations], and
  (b) the genuine compatibility conditions [Phi]_d = 0, d = 0..5, Phi = Laplace(u . grad |grad chi|^2)   [56 cubic].
Why a zero of G is a stage-9 jet (theorem.md, Prop. 3): induction on the level; if the levels < n form a stage-(n-1) jet
and [Phi]_(n-4) = 0, the level-n system is consistent (guide Prop. 4.2), and a consistent system is solved by any
solution of a row basis.
Krawczyk test in ball arithmetic (python-flint arb, 400 bits): K(Z) = z0 - Y G(z0) + (I - Y DG(Z)) (Z - z0) inside the
interior of the box Z proves a zero of G in Z (unique there).
usage: cert9.py jet.json [--rad 1e-40]"""
import jetsys  # noqa
import sys, json, time
import numpy as np, scipy.linalg as sla
from flint import arb, arb_mat, fmpz_mat, ctx
from jetsys import JetSys, E3, add

ctx.prec = 400
src = sys.argv[1]
RAD = float(sys.argv[sys.argv.index('--rad') + 1]) if '--rad' in sys.argv else 1e-40
D = json.load(open(src))
L = D['L']
assert L == 9
S = JetSys(L)
key = lambda s: tuple(int(v) for v in s.split(','))
Xs = [None] * S.n
for k_, v in D['chi'].items():
    Xs[S.ic[key(k_)]] = v
for c in range(3):
    for k_, v in D['u'][c].items():
        Xs[S.iu[c][key(k_)]] = v
lev, rlev = S.collev, S.rowlev
fix = S.fixed_mask('k')
# exact values of the fixed entries (level 1 and the normal form)
exact = {S.ic[(0, 0, 1)]: 1, S.iu[2][(0, 0, 0)]: 1, S.ic[(1, 0, 1)]: 1}
for i in np.nonzero(fix)[0]:
    exact.setdefault(int(i), 0)
free = np.nonzero(~fix)[0]
Xf = np.array([float(exact[i]) if i in exact else float(Xs[i]) for i in range(S.n)])
t0 = time.time()

# ---------------------------------------------------------------- (a) row bases of the level systems, exact ranks
Xlev1 = np.zeros(S.n); Xlev1[S.ic[(0, 0, 1)]] = 1; Xlev1[S.iu[2][(0, 0, 0)]] = 1
J1 = S.jacobian(Xlev1)                              # level-n rows x level-n columns: integer entries, 1-jet only
prow = []
for n in range(2, L + 1):
    rows = np.nonzero(rlev == n)[0]; cols = np.array([i for i in free if lev[i] == n])
    An = J1[np.ix_(rows, cols)]
    assert np.all(An == np.round(An))
    rk = int(np.linalg.matrix_rank(An))
    # the Laplace rows are put into the row basis first (needed in the proof: Delta chi_n = 0 must hold exactly),
    # then pivoted QR on the other rows projected off the Laplace row space
    il = np.array([j for j, r in enumerate(rows) if S.rows[r][0] == 'lap'])
    io = np.array([j for j, r in enumerate(rows) if S.rows[r][0] != 'lap'])
    Ql, _ = np.linalg.qr(An[il].T)
    Ao = An[io] - (An[io] @ Ql) @ Ql.T
    _, _, piv = sla.qr(Ao.T, pivoting=True, mode='economic')
    sel = np.sort(np.concatenate([il, io[piv[:rk - len(il)]]]))
    assert len(sel) == rk and set(il) <= set(sel)
    Az = fmpz_mat([[int(v) for v in r] for r in An])
    Asel = fmpz_mat([[int(v) for v in An[i]] for i in sel])
    assert Az.rank() == rk == Asel.rank() == len(cols) - (n + 5) + (0 if n > 2 else 2), (n, Az.rank(), rk)
    prow += [int(rows[i]) for i in sel]
print('row bases: %d equations (all Laplace rows included; exact ranks per level = #unknowns - (n+5); level 2: 13 - 5)' % len(prow), flush=True)
prow = np.array(prow)
lin = [(int(e), int(i), int(c)) for e, i, c in S.lin]
bil = [(int(e), int(a), int(b), int(c)) for e, a, b, c in S.bil]
con = {int(e): int(c) for e, c in S.con}
rowpos = {int(e): j for j, e in enumerate(prow)}
lin_p = [(rowpos[e], i, c) for e, i, c in lin if e in rowpos]
bil_p = [(rowpos[e], a, b, c) for e, a, b, c in bil if e in rowpos]
NB = len(prow)

# ---------------------------------------------------------------- (b) Phi = Laplace(u . grad F), generic number type
MON7 = [m for m in S.iu[0] if sum(m) <= 7]


def pdiff(f, i):
    out = {}
    for m, c in f.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = c * m[i]
    return out


def pmul_into(out, f, g, dmax):
    for m, c in f.items():
        dm = dmax - (m[0] + m[1] + m[2])
        if dm < 0:
            continue
        for n_, e in g.items():
            if n_[0] + n_[1] + n_[2] <= dm:
                k_ = (m[0] + n_[0], m[1] + n_[1], m[2] + n_[2])
                v = c * e
                out[k_] = out[k_] + v if k_ in out else v


def lap(f):
    out = {}
    for i in range(3):
        for m, c in pdiff(pdiff(f, i), i).items():
            out[m] = out[m] + c if m in out else c
    return out


PHI_MON = [m for m in S.iu[0] if sum(m) <= 5]
phipos = {m: j for j, m in enumerate(PHI_MON)}
assert len(PHI_MON) == 56


def phi_and_jac(X, cols_needed):
    """values of the 56 Phi coefficients and their derivatives w.r.t. the unknowns in cols_needed (dict col -> list of
    (row, value)); X a list of numbers (float or arb)"""
    chi = {m: X[i] for m, i in S.ic.items()}
    u = [{m: X[i] for m, i in S.iu[c].items()} for c in range(3)]
    B = [pdiff(chi, i) for i in range(3)]
    F = {}
    for i in range(3):
        pmul_into(F, B[i], B[i], 8)
    gF = [pdiff(F, i) for i in range(3)]
    UF = {}
    for c in range(3):
        pmul_into(UF, u[c], gF[c], 7)
    Phi = lap(UF)
    val = [Phi.get(m, 0) for m in PHI_MON]
    jac = {}
    need = set(int(c) for c in cols_needed)
    for m, i in S.ic.items():
        if i not in need:
            continue
        dF = {}
        for k in range(3):
            if m[k]:
                mk = list(m); mk[k] -= 1; mk = tuple(mk)
                pmul_into(dF, B[k], {mk: 2 * m[k]}, 8)
        dUF = {}
        for c in range(3):
            pmul_into(dUF, u[c], pdiff(dF, c), 7)
        jac[i] = [(phipos[mm], v) for mm, v in lap(dUF).items() if mm in phipos]
    for c in range(3):
        for m, i in S.iu[c].items():
            if i not in need:
                continue
            dUF = {}
            pmul_into(dUF, {m: 1}, gF[c], 7)
            jac[i] = [(phipos[mm], v) for mm, v in lap(dUF).items() if mm in phipos]
    return val, jac


def G_and_DG(X, cols, zero, want_jac=True):
    """G (list of NB + 56 numbers) and DG as dict (row, colpos) -> number, for the unknown columns cols"""
    g = [zero] * (NB + 56)
    for e, cst in con.items():
        if e in rowpos:
            g[rowpos[e]] = g[rowpos[e]] + cst
    for r, i, c in lin_p:
        g[r] = g[r] + c * X[i]
    for r, a, b, c in bil_p:
        g[r] = g[r] + c * X[a] * X[b]
    colpos = {int(c): j for j, c in enumerate(cols)}
    val, pj = phi_and_jac(X, cols if want_jac else [])
    for j, v in enumerate(val):
        g[NB + j] = v
    if not want_jac:
        return g, None
    dg = {}

    def acc(r, cpos, v):
        k_ = (r, cpos)
        dg[k_] = dg[k_] + v if k_ in dg else v
    for r, i, c in lin_p:
        if i in colpos:
            acc(r, colpos[i], c)
    for r, a, b, c in bil_p:
        if a in colpos:
            acc(r, colpos[a], c * X[b])
        if b in colpos:
            acc(r, colpos[b], c * X[a])
    for i, lst in pj.items():
        for r, v in lst:
            acc(NB + r, colpos[i], v)
    return g, dg


# ---------------------------------------------------------------- float stage: scaling, pivot columns, approximate inverse
prof = np.array([np.abs(Xf[lev == n]).max() for n in range(2, L + 1)])
lam = float(np.exp(np.polyfit(np.arange(2, L + 1) - 1, np.log(prof), 1)[0]))
gF_, dgF_ = G_and_DG(list(Xf), free, 0.0)
JG = np.zeros((NB + 56, len(free)))
for (r, c), v in dgF_.items():
    JG[r, c] = v
rsc = np.concatenate([lam ** (-(rlev[prow] - 1.0)), lam ** (-(np.array([sum(m) for m in PHI_MON]) + 3.0))])
csc = lam ** (lev[free] - 1.0)
JGs = rsc[:, None] * JG * csc[None, :]
sv = np.linalg.svd(JGs, compute_uv=False)
print('float: |G| = %.2e, DG is %d x %d, singular values: s_680/s_1 = %.1e, s_681/s_1 = %.1e (%.0f s)'
      % (np.linalg.norm(np.array(gF_) * rsc), JG.shape[0], JG.shape[1], sv[679] / sv[0], (sv[680] / sv[0]) if len(sv) > 680 else 0, time.time() - t0), flush=True)
assert JG.shape[0] == 680
_, _, piv = sla.qr(JGs, pivoting=True, mode='economic')
pc = np.sort(piv[:680])
cols = free[pc]
Msq = JGs[:, pc]
print('square block: cond %.2e' % np.linalg.cond(Msq), flush=True)
Yf = np.linalg.inv(Msq)                                   # approximate inverse of the scaled Jacobian

# ---------------------------------------------------------------- ball arithmetic
Xa = [arb(exact[i]) if i in exact else arb(Xs[i]) for i in range(S.n)]
g0, _ = G_and_DG(Xa, cols, arb(0), want_jac=False)
rs_a = [arb(float(v)) for v in rsc]; cs_a = [arb(float(csc[j])) for j in pc]
g0s = arb_mat(680, 1, [g0[r] * rs_a[r] for r in range(680)])
print('ball arithmetic: max |G(z0)| (scaled) <= %s (%.0f s)' % (max(abs(v) for v in g0s.entries()).str(5), time.time() - t0), flush=True)
# box Z: scaled coordinates y = (x - x0)/cs, |y_j| <= RAD
rad = arb(0, RAD)                                        # the ball [-RAD, RAD]
Xbox = list(Xa)
for j, i in enumerate(cols):
    Xbox[int(i)] = Xa[int(i)] + cs_a[j] * rad
_, dgB = G_and_DG(Xbox, cols, arb(0))
DGs = arb_mat(680, 680)
for (r, c), v in dgB.items():
    DGs[r, c] = v * rs_a[r] * cs_a[c]
Ya = arb_mat(680, 680, [arb(float(v)) for v in Yf.ravel()])
I = arb_mat(680, 680)
for j in range(680):
    I[j, j] = arb(1)
Cm = I - Ya * DGs
normC = max(sum(abs(Cm[i, j]) for j in range(680)) for i in range(680))
shift = Ya * g0s
Zm = arb_mat(680, 1, [rad] * 680)
K = Cm * Zm                                              # K(Z) - z0 = -Y G(z0) + (I - Y DG(Z)) (Z - z0)
worst = arb(0)
ok = True
for j in range(680):
    kj = K[j, 0] - shift[j, 0]
    bound = abs(kj.mid()) + kj.rad()
    if not (bound < arb(RAD)):
        ok = False
    worst = max(worst, bound.upper()) if hasattr(bound, 'upper') else worst
maxK = max((abs((K[j, 0] - shift[j, 0]).mid()) + (K[j, 0] - shift[j, 0]).rad()) for j in range(680))
print('Krawczyk: ||I - Y DG(Z)||_inf <= %s, max |K(Z) - z0| <= %s, box radius %.1e (scaled units)' % (normC.str(5), maxK.str(5), RAD))
print('KRAWCZYK TEST', 'PASSED: a zero of G exists (and is unique) in the box' if ok else 'FAILED', '(%.0f s)' % (time.time() - t0))
# invariants on the box
P = 2 * Xbox[S.ic[(0, 2, 0)]]; T = -Xbox[S.ic[(1, 1, 0)]]
u11 = Xbox[S.iu[0][(1, 0, 0)]]; u12 = Xbox[S.iu[0][(0, 1, 0)]]; u21 = Xbox[S.iu[1][(1, 0, 0)]]
W0 = -8 * T + 8 * Xbox[S.ic[(0, 1, 2)]]
print('on the box: P = %s, u11 = %s, T = %s, u12 = %s, u21 = %s' % (P.str(20), u11.str(20), T.str(20), u12.str(20), u21.str(20)))
print('on the box: W(0) = -8 T + 8 chi_012 = %s, s2 = (u12 + u21)/2 = %s' % (W0.str(20), ((u12 + u21) / 2).str(20)))
print('nonzero on the box: P %s, u11 %s, W0 %s' % (bool(abs(P) > 0), bool(abs(u11) > 0), bool(abs(W0) > 0)))
detQ = -(T + u12) * (T + u21) - (P + u11) ** 2
print('on the box: det Hess_perp psi = -(T+u12)(T+u21) - (P+u11)^2 = %s : %s' % (detQ.str(20), 'ELLIPTIC type (> 0)' if detQ > 0 else ('hyperbolic type (< 0)' if detQ < 0 else 'sign undecided')))
