# Last updated 2026-11-21 15:40 by the referee of X39 (Claude Opus 5.5)
"""X39 referee: independent pooled-kernel check of X39's canonical image (CF) and its sliding-fibre count.

Written from scratch by the X39 referee (Claude Opus 5.5), 2026-11-21. No code of X39, M63, M40 or the M63 referee's
engine is imported or executed; only the definitions are shared (the vacuum witness system of M18:
Delta chi = 0, div u = 0, [u, B] = 0, u.B = 1 with B = grad chi; Phi_k = [Delta(u.grad|grad chi|^2)]_k; level n means
chi of degree n, u of degree n-1; M40's invariant crossing normal form of the 2-jet with parameters h, g, s).

Method (different from X39's two engines, which complete the five named fibre directions one by one): at a random
invariant crossing 4-jet (levels 3, 4 solved with random free coordinates), assemble the WHOLE linear block B of the
equations of levels L-3, L-2, L-1 in ALL invariant unknowns of those levels, and the map P to the invariant rows of
Phi_(L-4). Then
  - dim ker B must be (top symbol at level L-1) + 5 = floor((L-1)/2) + 3 + 5   (X39's sliding-fibre count);
  - P(ker B) must contain every z-free invariant row, and its projection to the z-type rows must equal the span of
    X39's four canonical columns A_m, B_m, C_m, D_m (m = L-7; structure.md Sec. 2, (CF)), with alpha from M63's Omega.
This tests CF and the exhaustion of the fibre at once (no fibre directions are named).

usage (repository root): python swarm/X39/review/ref_pooled.py [exact|modp] L [L ...]
  exact: fmpq_mat over Q at the rational point; modp: nmod_mat modulo 2^61-1 (for large L; a CLAIM-level check).
  Options via environment: HGS="2,3,5" (default), SEED=1, NEG=1 (negative control: alpha + 1, must MISMATCH).
"""
import os
import sys
import time
import random
from fractions import Fraction as Fr
from math import comb
from flint import fmpq_mat, fmpq, nmod_mat

T0 = time.time()
PR = 2305843009213693951  # 2^61 - 1


# ------------------------------------------------------------------ sparse polynomials {(a, b, c): Fraction}
def padd(*ps):
    r = {}
    for p in ps:
        for m, c in p.items():
            r[m] = r.get(m, 0) + c
    return {m: c for m, c in r.items() if c}


def psc(c, p):
    return {m: c * v for m, v in p.items()} if c else {}


def pmul(p, q):
    r = {}
    for m, a in p.items():
        for n, b in q.items():
            k = (m[0] + n[0], m[1] + n[1], m[2] + n[2])
            r[k] = r.get(k, 0) + a * b
    return {m: c for m, c in r.items() if c}


def pd(p, i):
    r = {}
    for m, a in p.items():
        if m[i]:
            k = list(m)
            k[i] -= 1
            r[tuple(k)] = r.get(tuple(k), 0) + a * m[i]
    return r


def pgrad(p):
    return [pd(p, 0), pd(p, 1), pd(p, 2)]


def plap(p):
    return padd(pd(pd(p, 0), 0), pd(pd(p, 1), 1), pd(pd(p, 2), 2))


def pdot(a, b):
    return padd(*[pmul(x, y) for x, y in zip(a, b)])


def adv(a, b):
    """(a . grad) b for vector fields a, b"""
    return [padd(*[pmul(a[j], pd(b[i], j)) for j in range(3)]) for i in range(3)]


def degpart(p, d):
    return {m: c for m, c in p.items() if sum(m) == d}


def monos(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


# ------------------------------------------------------------------ the witness system
def residual(chi, u):
    B = pgrad(chi)
    A1, A2 = adv(u, B), adv(B, u)
    return {'lap': plap(chi), 'div': padd(pd(u[0], 0), pd(u[1], 1), pd(u[2], 2)),
            'b0': padd(A1[0], psc(-1, A2[0])), 'b1': padd(A1[1], psc(-1, A2[1])), 'b2': padd(A1[2], psc(-1, A2[2])),
            'dot': padd(pdot(u, B), {(0, 0, 0): -1})}


def linres(chi, u, f, w):
    """linearisation of residual at (chi, u) in the direction (f, w)"""
    B, b = pgrad(chi), pgrad(f)
    t1, t2, t3, t4 = adv(w, B), adv(B, w), adv(u, b), adv(b, u)
    br = [padd(t1[i], psc(-1, t2[i]), t3[i], psc(-1, t4[i])) for i in range(3)]
    return {'lap': plap(f), 'div': padd(pd(w[0], 0), pd(w[1], 1), pd(w[2], 2)),
            'b0': br[0], 'b1': br[1], 'b2': br[2], 'dot': padd(pdot(w, B), pdot(u, b))}


def rows(res, levels):
    """level-n rows: lap/div/bracket at degree n-2, dot at degree n-1"""
    out = {}
    for n in levels:
        for nm, p in res.items():
            d = n - 1 if nm == 'dot' else n - 2
            for m, c in p.items():
                if sum(m) == d and c:
                    out[(nm, m)] = c
    return out


def unknowns(n):
    """invariant unknowns at level n: chi, u_x odd in (y, z); u_y, u_z even"""
    out = [('chi', m) for m in monos(n) if (m[1] + m[2]) % 2 == 1]
    for i in range(3):
        par = 1 if i == 0 else 0
        out += [('u%d' % i, m) for m in monos(n - 1) if (m[1] + m[2]) % 2 == par]
    return out


def unit(unk):
    nm, m = unk
    if nm == 'chi':
        return {m: 1}, [{}, {}, {}]
    w = [{}, {}, {}]
    w[int(nm[1])] = {m: 1}
    return {}, w


def to_fq(c):
    c = Fr(c)
    return fmpq(c.numerator, c.denominator)


# ------------------------------------------------------------------ background through level 4
def background(h, g, s, rng):
    chi = {(0, 0, 1): Fr(1), (1, 1, 0): h, (1, 0, 1): Fr(1)}
    u = [{(0, 1, 0): h - g / 2, (0, 0, 1): Fr(1)}, {(1, 0, 0): 2 * s - h + g / 2}, {(0, 0, 0): Fr(1), (1, 0, 0): Fr(-1)}]
    assert not rows(residual(chi, u), [1, 2])
    for n in (3, 4):
        unk = unknowns(n)
        rhs = rows(residual(chi, u), [n])
        cols = [rows(linres({(0, 0, 1): 1}, [{}, {}, {(0, 0, 0): 1}], *unit(e)), [n]) for e in unk]
        keys = sorted(set(rhs).union(*[set(c) for c in cols]))
        M = fmpq_mat(len(keys), len(unk) + 1)
        for i, k in enumerate(keys):
            for j, c in enumerate(cols):
                if k in c:
                    M[i, j] = to_fq(c[k])
            M[i, len(unk)] = to_fq(-rhs.get(k, 0))
        R, rk = M.rref()
        piv = []
        for i in range(rk):
            j = next(j for j in range(len(unk) + 1) if R[i, j] != 0)
            assert j < len(unk), 'level %d inconsistent' % n
            piv.append((i, j))
        pc = {j for _, j in piv}
        x = [Fr(0)] * len(unk)
        for j in range(len(unk)):
            if j not in pc:
                x[j] = Fr(rng.randint(-9, 9), rng.randint(1, 7))
        for i, j in piv:
            v = Fr(str(R[i, len(unk)]))
            for k in range(len(unk)):
                if k not in pc and R[i, k] != 0:
                    v -= Fr(str(R[i, k])) * x[k]
            x[j] = v
        for e, v in zip(unk, x):
            f, w = unit(e)
            chi = padd(chi, psc(v, f))
            u = [padd(u[i], psc(v, w[i])) for i in range(3)]
        print('level %d: %d invariant unknowns, rank %d, free %d' % (n, len(unk), rk, len(unk) - rk), flush=True)
    assert not rows(residual(chi, u), [1, 2, 3, 4]), 'background fails'
    return chi, u


def omega(chi, u, h, g, s):
    q = 2 * u[2].get((2, 0, 0), 0)
    uy = u[1].get((2, 0, 0), 0)
    ux = u[0].get((1, 1, 0), 0)
    ch = chi.get((2, 1, 0), 0)
    return (-13440 * h * uy - 20160 * h * ux + 53760 * s * ch + q * (134400 * h * h + 134400 * h * s - 107520 * s * s)
            + 967680 * h ** 3 * s - 436800 * h * h * g * s + 322560 * h * h * s * s - 430080 * h * g * s * s
            - 967680 * h * s ** 3 - 40320 * h * s + 3360 * g * s)


def harm(n, imag=False):
    """Re (x+iy)^n or Im (x+iy)^n"""
    return {(n - j, j, 0): Fr(comb(n, j) * (-1) ** (j // 2)) for j in range(n + 1) if j % 2 == int(imag)}


def cf_columns(m, h, g, s, alpha):
    if s == 0:          # X39's (CF0), structure.md Sec. 4b: z R_(m+2), z x^(m+2), z r2 R_m, z^2 S_(m+1)
        Z, r2 = {(0, 0, 1): 1}, {(2, 0, 0): 1, (0, 2, 0): 1}
        return [pmul(Z, harm(m + 2)), {(m + 2, 0, 1): Fr(1)}, pmul(Z, pmul(r2, harm(m))),
                pmul(pmul(Z, Z), harm(m + 1, True))]
    H, P, v = h + 2 * s, 5 * h + 4 * s, g - 4 * h + 4 * s
    E, beta, t = (s - h) * P, 3 * P * v, 36 * h * (2 * h + s)
    c = (4 * alpha + 30 * E + (m - 3) * beta) / (m + 1)
    Z, Y = {(0, 0, 1): 1}, {(0, 1, 0): 1}
    r2 = {(2, 0, 0): 1, (0, 2, 0): 1}
    Rm = harm(m)
    A = pmul(Z, harm(m + 2))
    Bc = {(m + 2, 0, 1): Fr(1)}
    C = padd(psc(-2 * H, pmul(Z, pmul(r2, Rm))), pmul(pmul(Z, Z), harm(m + 1, True)))
    D = padd(pmul(Z, padd(psc(t, pmul(pmul(Y, Y), Rm)), psc(c, pmul(r2, Rm)))),
             psc(-6 * H, pmul(pmul(Z, Z), pmul(Y, Rm))), pmul(pmul(Z, pmul(Z, Z)), Rm))
    return [A, Bc, C, D]


class Lin:
    """rank / kernel helpers for exact or mod-p matrices (columns given as dicts over row keys)"""

    def __init__(self, mode):
        self.mode = mode

    def mat(self, cols, keys):
        idx = {k: i for i, k in enumerate(keys)}
        if self.mode == 'exact':
            M = fmpq_mat(len(keys), len(cols))
            for j, c in enumerate(cols):
                for k, v in c.items():
                    M[idx[k], j] = to_fq(v)
        else:
            M = nmod_mat(len(keys), len(cols), PR)
            for j, c in enumerate(cols):
                for k, v in c.items():
                    v = Fr(v)
                    M[idx[k], j] = (v.numerator % PR) * pow(v.denominator % PR, PR - 2, PR) % PR
        return M

    def kernel(self, M):
        R, rk = M.rref()
        nc = M.ncols()
        piv = []
        for i in range(rk):
            piv.append(next(j for j in range(nc) if R[i, j] != 0))
        free = [j for j in range(nc) if j not in set(piv)]
        K = (fmpq_mat if self.mode == 'exact' else (lambda r, c: nmod_mat(r, c, PR)))(nc, len(free))
        for k, f in enumerate(free):
            K[f, k] = 1
            for i, p in enumerate(piv):
                if R[i, f] != 0:
                    K[p, k] = -R[i, f]
        return K


def run(L, mode, h, g, s, seed):
    rng = random.Random(seed)
    chi, u = background(h, g, s, rng)
    om = omega(chi, u, h, g, s)
    H = h + 2 * s
    alpha = -om / (17920 * h * s) - Fr(3, 2) * H * H if s else None
    if os.environ.get('NEG') and s:
        alpha += 1          # negative control: a wrong alpha must give joined rank 5
    lv = [L - 3, L - 2, L - 1]
    unk = [e for n in lv for e in unknowns(n)]
    bcols, pcols = [], []
    t1 = time.time()
    for e in unk:
        f, w = unit(e)
        bcols.append(rows(linres(chi, u, f, w), lv))
        B, b = pgrad(chi), pgrad(f)
        F = pdot(B, B)
        raw = padd(pdot(w, pgrad(F)), pdot(u, pgrad(psc(2, pdot(B, b)))))
        pcols.append(degpart(plap(degpart(raw, L - 2)), L - 4))
    bkeys = sorted(set().union(*[set(c) for c in bcols]))
    inv_rows = [m for m in monos(L - 4) if (m[1] + m[2]) % 2 == 1]
    assert all(m in inv_rows for c in pcols for m in c), 'non-invariant Phi row'
    zt = [m for m in inv_rows if m[2] >= 1]
    zf = [m for m in inv_rows if m[2] == 0]
    lin = Lin(mode)
    Bm = lin.mat(bcols, bkeys)
    Pm = lin.mat(pcols, inv_rows)
    K = lin.kernel(Bm)
    img = Pm * K
    top = (L - 1) // 2 + 3
    rk_all = img.rank()
    # rows: inv_rows order; z-type projection
    zidx = [inv_rows.index(m) for m in zt]
    if mode == 'exact':
        Iz = fmpq_mat(len(zt), img.ncols())
    else:
        Iz = nmod_mat(len(zt), img.ncols(), PR)
    for a, i in enumerate(zidx):
        for j in range(img.ncols()):
            Iz[a, j] = img[i, j]
    rz = Iz.rank()
    CF = lin.mat(cf_columns(L - 7, h, g, s, alpha), zt)
    if mode == 'exact':
        J = fmpq_mat(len(zt), Iz.ncols() + 4)
    else:
        J = nmod_mat(len(zt), Iz.ncols() + 4, PR)
    for i in range(len(zt)):
        for j in range(Iz.ncols()):
            J[i, j] = Iz[i, j]
        for j in range(4):
            J[i, Iz.ncols() + j] = CF[i, j]
    rj, rcf = J.rank(), CF.rank()
    ok = (K.ncols() == top + 5 and rk_all == len(zf) + rz and rz == 4 and rcf == 4 and rj == 4)
    print('L %d %s (h,g,s)=(%s,%s,%s) seed %d: unknowns %d, eq rows %d, ker B %d (expect %d+5), image rank %d '
          '(z-free rows %d), z-type image rank %d, CF rank %d, joined %d -> %s  [%.1fs]'
          % (L, mode, h, g, s, seed, len(unk), len(bkeys), K.ncols(), top, rk_all, len(zf), rz, rcf, rj,
             'CF+EXHAUSTION OK' if ok else 'MISMATCH', time.time() - t1), flush=True)
    return ok


if __name__ == '__main__':
    mode = sys.argv[1]
    Ls = [int(a) for a in sys.argv[2:]]
    h, g, s = [Fr(x) for x in os.environ.get('HGS', '2,3,5').split(',')]
    seed = int(os.environ.get('SEED', '1'))
    allok = True
    for L in Ls:
        allok &= run(L, mode, h, g, s, seed)
    print('ALL OK' if allok else 'SOME MISMATCH', '(%.1fs)' % (time.time() - T0), flush=True)
