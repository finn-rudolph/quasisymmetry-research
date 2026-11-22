# Last updated 2026-11-22 02:42 by the referee of M66 (Claude Opus 5.5)
"""Referee check of step (2) of M66's certificate `c2_cert10.py` with code that shares nothing with engine G1
(`m66lib.py`) or the pooled engine (`prior/general_pooled.py`) except python-flint's linear algebra.

At an EXACT rational stage-4 jet x1 next to M36's certified jet (its levels <= 4 rounded to DIG digits, levels 3-4
re-solved exactly with M36's own equation table `swarm/M36/jetsys.py` as the exporter and a fresh Gauss elimination;
free coordinates = the jet's values):
  B   = Jacobian of jetsys's rows of levels 7, 8, 9 in the unknowns of levels 7, 8, 9 (exact, from jetsys's integer
        bilinear table; depends on levels <= 3 of x1);
  ker B exactly (fmpq_mat), its dimension (M66: 23);
  for each kernel vector k: Phi_6(x1 + k) - Phi_6(x1), Phi_6 = [Delta(u.grad|grad chi|^2)]_6 evaluated by plain
        polynomial multiplication (own code; quadratic terms in k vanish by degree);
  reports the rank of the image on all rows, z-free rows, z-type rows and on rows with z-exponent >= c (M66: 14 / 7 /
  7 / filtration 7, 4, 2, 0, 0, 0), i.e. that no fibre direction reaches a coefficient with z-exponent >= 4.
Negative control: the same with one level-3 coefficient moved so that x1 is no longer a stage-4 jet (the kernel and
the image change; M66 met kernel 21 at a non-solution, `result.md` Sec. 4.2).
usage: python swarm/M66/review/ref_fibre10.py swarm/M36/runs/real_jet9_a.json [DIG]
"""
import sys, json, time
from fractions import Fraction as Fr
from decimal import Decimal, Context
sys.path.insert(0, 'swarm/M36')
from jetsys import JetSys
from flint import fmpq_mat, fmpq

t0 = time.time()
path = sys.argv[1]
DIG = int(sys.argv[2]) if len(sys.argv) > 2 else 40
L = 10
S = JetSys(L - 1)                      # stage-9 coefficient space (levels <= 9)
d = json.load(open(path))
key = lambda s_: tuple(int(v) for v in s_.split(','))


def rat(v):
    v = Decimal(v.strip())
    return Fr(Context(prec=DIG).plus(v)) if v != 0 else Fr(0)


X = [Fr(0)] * S.n
for k_, v in d['chi'].items():
    m = key(k_)
    if 3 <= sum(m) <= 4:
        X[S.ic[m]] = rat(v)
for c in range(3):
    for k_, v in d['u'][c].items():
        m = key(k_)
        if 2 <= sum(m) <= 3:
            X[S.iu[c][m]] = rat(v)
# levels 1-2: M36's axis-type normal form, built exactly from the jet's (P, h, u11, u12, u21) (h = chi_xy = -T)
P_ = -2 * rat(d['chi']['2,0,0']); h_ = rat(d['chi']['1,1,0'])
u11_, u12_, u21_ = rat(d['u'][0]['1,0,0']), rat(d['u'][0]['0,1,0']), rat(d['u'][1]['1,0,0'])
for m, v in {(0, 0, 1): 1, (2, 0, 0): -P_ / 2, (0, 2, 0): P_ / 2, (1, 1, 0): h_, (1, 0, 1): 1}.items():
    X[S.ic[m]] = Fr(v)
for c, dd in enumerate([{(1, 0, 0): u11_, (0, 1, 0): u12_, (0, 0, 1): 1}, {(1, 0, 0): u21_, (0, 1, 0): -u11_},
                        {(0, 0, 0): 1, (1, 0, 0): -1}]):
    for m, v in dd.items():
        X[S.iu[c][m]] = Fr(v)
print('%s, coefficients rounded to %d digits' % (path, DIG))
print('2-jet (P, h, u11, u12, u21) = (%.6f, %.6f, %.6f, %.6f, %.6f); W0 = 4 (h - u12) = %.4f'
      % (float(P_), float(h_), float(u11_), float(u12_), float(u21_), 4 * float(h_ - u12_)))
lev = S.collev
rlev = S.rowlev


def exact_jac(X, rowsel, colsel):
    """Jacobian of jetsys's residual, rows rowsel x cols colsel, exact (Fractions)"""
    ri = {r: a for a, r in enumerate(rowsel)}
    ci = {c: b for b, c in enumerate(colsel)}
    J = {}
    for e, i, c in S.lin:
        if e in ri and i in ci:
            J[(ri[e], ci[i])] = J.get((ri[e], ci[i]), 0) + int(c)
    for e, i1, i2, c in S.bil:
        if e not in ri:
            continue
        if i1 in ci and X[i2]:
            J[(ri[e], ci[i1])] = J.get((ri[e], ci[i1]), 0) + int(c) * X[i2]
        if i2 in ci and X[i1]:
            J[(ri[e], ci[i2])] = J.get((ri[e], ci[i2]), 0) + int(c) * X[i1]
    return J


def tomat(J, nr, nc):
    M = fmpq_mat(nr, nc)
    for (a, b), v in J.items():
        if v:
            v = Fr(v)
            M[a, b] = fmpq(v.numerator, v.denominator)
    return M


def kernel(M):
    R, rk = M.rref()
    nc = M.ncols()
    piv = [next(j for j in range(nc) if R[i, j] != 0) for i in range(rk)]
    free = [j for j in range(nc) if j not in set(piv)]
    out = []
    for f in free:
        v = [Fr(0)] * nc
        v[f] = Fr(1)
        for i, p in enumerate(piv):
            if R[i, f] != 0:
                v[p] = -Fr(str(R[i, f]))
        out.append(v)
    return out, rk


# ---- re-solve levels 3 and 4 exactly (jetsys rows of levels 3, 4; jetsys is linear in levels 3-4 at a fixed 2-jet)
def resolve34(X):
    rows34 = [e for e in range(S.m) if rlev[e] in (3, 4)]
    cols34 = [i for i in range(S.n) if lev[i] in (3, 4)]
    # residual is affine in (levels 3,4) given levels <= 2 (no product of two level >= 3 coefficients at level <= 4)
    X0 = list(X)
    for i in cols34:
        X0[i] = Fr(0)
    r0 = S.residual_exact(X0)
    J = exact_jac(X0, rows34, cols34)
    M = fmpq_mat(len(rows34), len(cols34) + 1)
    for (a, b), v in J.items():
        if v:
            M[a, b] = fmpq(Fr(v).numerator, Fr(v).denominator)
    for a, e in enumerate(rows34):
        v = -Fr(r0[e])
        M[a, len(cols34)] = fmpq(v.numerator, v.denominator)
    R, rk = M.rref()
    piv = []
    for i in range(rk):
        j = next(j for j in range(len(cols34) + 1) if R[i, j] != 0)
        assert j < len(cols34), 'levels 3-4 inconsistent at this 2-jet'
        piv.append((i, j))
    pc = {j for _, j in piv}
    Y = list(X)
    for i, j in piv:
        v = Fr(str(R[i, len(cols34)]))
        for k in range(len(cols34)):
            if k not in pc and R[i, k] != 0:
                v -= Fr(str(R[i, k])) * X[cols34[k]]
        Y[cols34[j]] = v
    return Y, len(cols34) - rk


X1, nfree = resolve34(X)
res = S.residual_exact(X1)
bad = [e for e in range(S.m) if rlev[e] <= 4 and res[e] != 0]
print('x1: levels 3-4 re-solved exactly (%d free coordinates kept from the jet); jetsys rows of levels <= 4 violated: %d'
      % (nfree, len(bad)))
dmax = max(abs(X1[i] - X[i]) for i in range(S.n) if lev[i] in (3, 4))
print('   max change of a level-3/4 coordinate by the re-solve: %.2e' % float(dmax))


# ---- own polynomial code for Phi_k
def pmul(p, q, dmax=99):
    r = {}
    for m, a in p.items():
        for n_, b in q.items():
            k = (m[0] + n_[0], m[1] + n_[1], m[2] + n_[2])
            if sum(k) <= dmax:
                r[k] = r.get(k, 0) + a * b
    return r


def pd(p, i):
    r = {}
    for m, a in p.items():
        if m[i]:
            k = list(m); k[i] -= 1
            r[tuple(k)] = r.get(tuple(k), 0) + a * m[i]
    return r


def padd(*ps):
    r = {}
    for p in ps:
        for m, a in p.items():
            r[m] = r.get(m, 0) + a
    return r


def phi(Xv, k):
    """[Delta(u.grad|grad chi|^2)]_k from the coefficient vector (degree-(k+2) part of u.grad F, then Laplacian)"""
    chi = {m: Xv[S.ic[m]] for m in S.ic if Xv[S.ic[m]]}
    u = [{m: Xv[S.iu[c][m]] for m in S.iu[c] if Xv[S.iu[c][m]]} for c in range(3)]
    Bv = [pd(chi, i) for i in range(3)]
    F = padd(*[pmul(b, b, k + 3) for b in Bv])
    g = [pd(F, i) for i in range(3)]
    w = padd(*[pmul(u[i], g[i], k + 2) for i in range(3)])
    w = {m: a for m, a in w.items() if sum(m) == k + 2}
    out = padd(*[pd(pd(w, i), i) for i in range(3)])
    return {m: a for m, a in out.items() if a}


def analyse(Xb, label):
    rows = [e for e in range(S.m) if rlev[e] in (7, 8, 9)]
    cols = [i for i in range(S.n) if lev[i] in (7, 8, 9)]
    J = exact_jac(Xb, rows, cols)
    K, rk = kernel(tomat(J, len(rows), len(cols)))
    mons6 = [(a, b, 6 - a - b) for a in range(6, -1, -1) for b in range(6 - a, -1, -1)]
    base = phi(Xb, 6)
    img = []
    for kv in K:
        Y = list(Xb)
        for j, c in enumerate(cols):
            if kv[j]:
                Y[c] = Y[c] + kv[j]
        p = phi(Y, 6)
        img.append([p.get(m, 0) - base.get(m, 0) for m in mons6])

    def rank_on(sel):
        idx = [i for i, m in enumerate(mons6) if sel(m)]
        if not idx or not img:
            return 0
        return tomat({(a, b): img[b][i] for a, i in enumerate(idx) for b in range(len(img))}, len(idx), len(img)).rank()
    filt = [rank_on(lambda m, c=c: m[2] >= c) for c in range(1, 7)]
    print('%s: B %d x %d, rank %d, ker %d; image rank all %d, z-free %d of 7, z-type %d of 21 (coker %d); '
          'filtration (rows z^>=1..6): %s (%.0fs)' % (label, len(rows), len(cols), rk, len(K), rank_on(lambda m: True),
                                                      rank_on(lambda m: m[2] == 0), filt[0], 21 - filt[0], filt,
                                                      time.time() - t0), flush=True)
    return len(K), filt


nk, filt = analyse(X1, 'x1 (stage-4 jet)')
ok = nk == 23 and filt == [7, 4, 2, 0, 0, 0]
# negative control: break the level-3 equations (one level-3 coefficient moved, not re-solved) -> not a stage-4 jet
Xc = list(X1)
Xc[S.ic[(3, 0, 0)]] = Xc[S.ic[(3, 0, 0)]] + Fr(1, 3)
nk2, filt2 = analyse(Xc, 'control (chi_xxx += 1/3: not a jet)')
ctl = (nk2, filt2) != (nk, filt)
print('control changes the result: %s' % ctl)
print('VERDICT: %s' % ('ker B = 23 and no fibre direction reaches z^>=4 at x1' if ok and ctl else 'CHECK FAILED'))
