# Last updated 2026-11-22 00:45 by the brief writer of M66 (Claude Opus 5.5)
"""M66 prior-art test (I16): the stage-L fibre image at GENERAL (non-invariant) axis-type jets.

Adapted from the X39 referee's pooled engine `swarm/X39/review/ref_pooled.py` (same definitions, same method; the
parity restriction is dropped and the 2-jet is the general axis-type one).  Vacuum witness system (M18):
Delta chi = 0, div u = 0, [u, B] = 0, u.B = 1, B = grad chi; Phi_k = [Delta(u.grad|grad chi|^2)]_k; level n = chi of
degree n, u of degree n-1.  Axis-type normal form (M36 `theorem.md`, M63 Sec. 1): B(0) = u(0) = e_z,
Hess chi(0) = [[-P, h, 1], [h, P, 0], [1, 0, 0]], grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]
(M36's T = -h; invariant type P = u11 = 0, u12 = h - g/2, u21 = 2s - h + g/2; strain (u11, (u12 + u21)/2)).

Method: at a 4-jet (levels 3, 4 solved, free coordinates random), assemble the whole linear block B of the equations of
levels L-3, L-2, L-1 in ALL unknowns of those levels (the stage-(L-1) jets with fixed levels <= L-4 are an affine space
with direction ker B, M36 Lemma 1), and the linear map P of Phi_(L-4) on those unknowns (levels 5, 6 of the jet never
enter B or P).  Print dim ker B, the rank of P(ker B) on the z-free rows, on the z-type rows, and on the rows with
z-exponent >= k (the triangular filtration of M63), so that coker = (#z-type rows) - (z-type rank).
With INV=1 the 4-jet is half-turn invariant (P = u11 = 0, odd free coordinates 0) and the ranks are also split into
the invariant rows (b + c odd) and the odd rows.

usage (repository root): python swarm/M66/prior/general_pooled.py [exact|modp] L [L ...]   (seconds per L)
  env: J2="P,h,u11,u12,u21" (default: random small rationals from SEED), SEED=1, INV=1 (half-turn invariant 4-jet),
  J4=<M36 jet json> (`swarm/M36/runs/real_jet9_{a,ell}.json`: its levels <= 4 rounded to DIG=40 significant digits
  and re-solved), FULL=1 (with J4: the jet's own Phi_(L-4) modulo the image, float least squares; only the line
  L = 10 is meaningful for a stage-9 jet), SVD=1 (singular values of the z-type image), PRIME=<p> with MODBG=1
  (levels 3-4 solved mod p too, for 2-jets with sqrt(-1) mod p; p = 2305843009213693921 is 1 mod 4).
All logs: `swarm/M66/prior/run_all.sh`.
"""
import os
import sys
import time
import json
from decimal import Decimal, Context
import random
from fractions import Fraction as Fr
from flint import fmpq_mat, fmpq, nmod_mat

T0 = time.time()
PR = int(os.environ.get('PRIME', '2305843009213693951'))  # default 2^61 - 1; 2305843009213693921 = 1 mod 4
MODBG = int(os.environ.get('MODBG', '0'))  # 1: solve levels 3-4 mod PR too (2-jets with sqrt(-1) mod PR)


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
    return [padd(*[pmul(a[j], pd(b[i], j)) for j in range(3)]) for i in range(3)]


def degpart(p, d):
    return {m: c for m, c in p.items() if sum(m) == d}


def monos(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def residual(chi, u):
    B = pgrad(chi)
    A1, A2 = adv(u, B), adv(B, u)
    return {'lap': plap(chi), 'div': padd(pd(u[0], 0), pd(u[1], 1), pd(u[2], 2)),
            'b0': padd(A1[0], psc(-1, A2[0])), 'b1': padd(A1[1], psc(-1, A2[1])), 'b2': padd(A1[2], psc(-1, A2[2])),
            'dot': padd(pdot(u, B), {(0, 0, 0): -1})}


def linres(chi, u, f, w):
    B, b = pgrad(chi), pgrad(f)
    t1, t2, t3, t4 = adv(w, B), adv(B, w), adv(u, b), adv(b, u)
    br = [padd(t1[i], psc(-1, t2[i]), t3[i], psc(-1, t4[i])) for i in range(3)]
    return {'lap': plap(f), 'div': padd(pd(w[0], 0), pd(w[1], 1), pd(w[2], 2)),
            'b0': br[0], 'b1': br[1], 'b2': br[2], 'dot': padd(pdot(w, B), pdot(u, b))}


def rows(res, levels):
    out = {}
    for n in levels:
        for nm, p in res.items():
            d = n - 1 if nm == 'dot' else n - 2
            for m, c in p.items():
                if sum(m) == d and c:
                    out[(nm, m)] = c
    return out


def is_inv(e):
    """half-turn about e_x: chi, u_x odd in (y, z) [b + c odd]; u_y, u_z even"""
    nm, m = e
    par = 1 if nm in ('chi', 'u0') else 0
    return (m[1] + m[2]) % 2 == par


def unknowns(n):
    out = [('chi', m) for m in monos(n)]
    for i in range(3):
        out += [('u%d' % i, m) for m in monos(n - 1)]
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


def modp(v):
    v = Fr(v)
    return (v.numerator % PR) * pow(v.denominator % PR, PR - 2, PR) % PR


def two_jet(P, h, u11, u12, u21):
    chi = {(0, 0, 1): Fr(1), (2, 0, 0): -P / 2, (0, 2, 0): P / 2, (1, 1, 0): h, (1, 0, 1): Fr(1)}
    u = [{(1, 0, 0): u11, (0, 1, 0): u12, (0, 0, 1): Fr(1)}, {(1, 0, 0): u21, (0, 1, 0): -u11},
         {(0, 0, 0): Fr(1), (1, 0, 0): Fr(-1)}]
    chi = {m: c for m, c in chi.items() if c}
    u = [{m: c for m, c in w.items() if c} for w in u]
    assert not rows(residual(chi, u), [1, 2]), '2-jet fails'
    return chi, u


def background(j2, rng, inv, target=None):
    """levels 3 and 4 solved JOINTLY (at general 2-jets the level-4 system needs the stage-4 condition Phi_0 = 0 on the
    3-jet, which is odd and vanishes on invariant jets); the system is linear in (level 3, level 4) at a fixed 2-jet;
    free coordinates random (odd ones 0 if inv), or taken from target = (chi, u) of a given jet"""
    chi, u = two_jet(*j2)
    unk = unknowns(3) + unknowns(4)
    rhs = rows(residual(chi, u), [3, 4])
    cols = [rows(linres(chi, u, *unit(e)), [3, 4]) for e in unk]
    keys = sorted(set(rhs).union(*[set(c) for c in cols]))
    M = nmod_mat(len(keys), len(unk) + 1, PR) if MODBG else fmpq_mat(len(keys), len(unk) + 1)
    cv = modp if MODBG else to_fq
    for i, k in enumerate(keys):
        for j, c in enumerate(cols):
            if k in c:
                M[i, j] = cv(c[k])
        M[i, len(unk)] = cv(-rhs.get(k, 0))
    R, rk = M.rref()
    piv = []
    for i in range(rk):
        j = next(j for j in range(len(unk) + 1) if R[i, j] != 0)
        assert j < len(unk), 'levels 3-4 inconsistent'
        piv.append((i, j))
    pc = {j for _, j in piv}
    x = [Fr(0)] * len(unk)
    nfree = 0
    for j in range(len(unk)):
        if j not in pc:
            nfree += 1
            nm, m = unk[j]
            if target is not None:
                x[j] = target[0].get(m, Fr(0)) if nm == 'chi' else target[1][int(nm[1])].get(m, Fr(0))
            elif inv and not is_inv(unk[j]):
                x[j] = Fr(0)
            else:
                x[j] = Fr(rng.randint(-9, 9), rng.randint(1, 7))
    for i, j in piv:
        if MODBG:
            v = int(R[i, len(unk)])
            for k in range(len(unk)):
                if k not in pc and int(R[i, k]) != 0:
                    v -= int(R[i, k]) * modp(x[k])
            x[j] = v % PR
            continue
        v = Fr(str(R[i, len(unk)]))
        for k in range(len(unk)):
            if k not in pc and R[i, k] != 0:
                v -= Fr(str(R[i, k])) * x[k]
        x[j] = v
    if MODBG:
        x = [modp(v) for v in x]
    for e, v in zip(unk, x):
        f, w = unit(e)
        chi = padd(chi, psc(v, f))
        u = [padd(u[i], psc(v, w[i])) for i in range(3)]
    print('levels 3-4: %d unknowns, rank %d, free %d' % (len(unk), rk, nfree), flush=True)
    if MODBG:
        assert all(modp(c) == 0 for c in rows(residual(chi, u), [1, 2, 3, 4]).values()), 'background fails mod p'
    else:
        assert not rows(residual(chi, u), [1, 2, 3, 4]), 'background fails'
    if inv:
        odd = [('chi', m) for m in chi if not is_inv(('chi', m))]
        odd += [('u%d' % i, m) for i in range(3) for m in u[i] if not is_inv(('u%d' % i, m))]
        assert not odd, ('invariant background has odd terms', odd[:5])
    return chi, u


def load_m36(path, dig):
    """M36 jet json (`swarm/M36/runs/real_jet9_*.json`; M36's frame is this one, h = chi_xy = -T) -> (2-jet, target):
    every coefficient rounded to dig significant digits as a rational; levels 3, 4 are then re-solved exactly with the
    jet's values as free coordinates (the jet satisfies them to 1e-59, so the pivots move by ~10^-dig)"""
    d = json.load(open(path))

    def rat(x):
        """exact value of the decimal string (exponent notation included), then rounded to dig significant digits"""
        v = Decimal(x.strip())
        if v == 0:
            return Fr(0)
        return Fr(Context(prec=dig).plus(v))

    def poly(dd):
        return {tuple(int(t) for t in k.split(',')): rat(v) for k, v in dd.items() if rat(v) != 0}
    chi = poly(d['chi'])
    u = [poly(w) for w in d['u']]
    P = -2 * chi.get((2, 0, 0), 0)
    h = chi.get((1, 1, 0), 0)
    j2 = (P, h, u[0].get((1, 0, 0), 0), u[0].get((0, 1, 0), 0), u[1].get((1, 0, 0), 0))
    assert chi.get((0, 2, 0), 0) == P / 2 and u[1].get((0, 1, 0), 0) == -j2[2], 'not in normal form'
    return j2, (chi, u)


class Lin:
    def __init__(self, mode):
        self.mode = mode

    def new(self, r, c):
        return fmpq_mat(r, c) if self.mode == 'exact' else nmod_mat(r, c, PR)

    def mat(self, cols, keys):
        idx = {k: i for i, k in enumerate(keys)}
        M = self.new(len(keys), len(cols))
        for j, c in enumerate(cols):
            for k, v in c.items():
                if k not in idx:
                    continue
                if self.mode == 'exact':
                    M[idx[k], j] = to_fq(v)
                else:
                    v = Fr(v)
                    M[idx[k], j] = (v.numerator % PR) * pow(v.denominator % PR, PR - 2, PR) % PR
        return M

    def kernel(self, M):
        R, rk = M.rref()
        nc = M.ncols()
        piv = [next(j for j in range(nc) if R[i, j] != 0) for i in range(rk)]
        free = [j for j in range(nc) if j not in set(piv)]
        K = self.new(nc, len(free))
        for k, f in enumerate(free):
            K[f, k] = 1
            for i, p in enumerate(piv):
                if R[i, f] != 0:
                    K[p, k] = -R[i, f]
        return K

    def sub_rows(self, M, idx):
        S = self.new(len(idx), M.ncols())
        for a, i in enumerate(idx):
            for j in range(M.ncols()):
                S[a, j] = M[i, j]
        return S


def run(L, mode, j2, seed, inv, target=None, full=None):
    rng = random.Random(seed + 1000)
    chi, u = background(j2, rng, inv, target)
    lv = [L - 3, L - 2, L - 1]
    unk = [e for n in lv for e in unknowns(n)]
    bcols, pcols = [], []
    t1 = time.time()
    B, F = pgrad(chi), None
    F = pdot(B, B)
    gF = pgrad(F)
    for e in unk:
        f, w = unit(e)
        bcols.append(rows(linres(chi, u, f, w), lv))
        b = pgrad(f)
        raw = padd(pdot(w, gF), pdot(u, pgrad(psc(2, pdot(B, b)))))
        pcols.append(degpart(plap(degpart(raw, L - 2)), L - 4))
    bkeys = sorted(set().union(*[set(c) for c in bcols]))
    allrows = monos(L - 4)
    lin = Lin(mode)
    Bm = lin.mat(bcols, bkeys)
    Pm = lin.mat(pcols, allrows)
    K = lin.kernel(Bm)
    img = Pm * K
    zf = [i for i, m in enumerate(allrows) if m[2] == 0]
    zt = [i for i, m in enumerate(allrows) if m[2] >= 1]
    r_all = img.rank()
    r_zf = lin.sub_rows(img, zf).rank()
    r_zt = lin.sub_rows(img, zt).rank()
    filt = []
    for k in range(1, L - 3):
        idx = [i for i, m in enumerate(allrows) if m[2] >= k]
        filt.append(lin.sub_rows(img, idx).rank() if idx else 0)
    top = (L - 1) + 5
    print('L %d %s 2-jet (P,h,u11,u12,u21)=(%s) inv=%d: unknowns %d, eq rows %d, ker B %d (= top %d + %d), '
          'image rank %d: z-free %d of %d rows, z-type %d of %d rows -> coker %d; rank on rows with z^k, k>=1..: %s '
          '[%.1fs]' % (L, mode, ','.join(str(x) for x in j2), inv, len(unk), len(bkeys), K.ncols(), top,
                       K.ncols() - top, r_all, r_zf, len(zf), r_zt, len(zt), len(zt) - r_zt, filt, time.time() - t1),
          flush=True)
    if os.environ.get('SVD') and mode == 'exact':
        # conditioning of the z-type image: singular values of P_z . orth(ker B) in float64 (exact data)
        import numpy as np
        Kf = np.array([[float(Fr(str(K[i, j]))) for j in range(K.ncols())] for i in range(K.nrows())])
        Q_, _ = np.linalg.qr(Kf)
        Pf = np.array([[float(Fr(str(Pm[i, j]))) for j in range(Pm.ncols())] for i in zt])
        sv = np.linalg.svd(Pf @ Q_, compute_uv=False)
        print('   singular values of the z-type image (orthonormal fibre basis), sv_k / sv_1: %s'
              % ' '.join('%.1e' % (x / sv[0]) for x in sv[:9]), flush=True)
    if full is not None and mode == 'exact':
        # the jet's own Phi_(L-4) (full nonlinear, from the rounded jet through level L-1) modulo the image:
        # zero iff the (L-4)... levels <= L-4 of the jet extend to stage L (M36 Lemma 1); float least squares
        import numpy as np
        fc, fu = full
        fc = {m: c for m, c in fc.items() if sum(m) <= L - 1}
        fu = [{m: c for m, c in w.items() if sum(m) <= L - 2} for w in fu]
        Bf = pgrad(fc)
        phi = degpart(plap(degpart(pdot(fu, pgrad(pdot(Bf, Bf))), L - 2)), L - 4)
        phi0 = degpart(plap(degpart(pdot(fu, pgrad(pdot(Bf, Bf))), L - 3)), L - 5)
        vec = np.array([float(phi.get(m, 0)) for m in allrows])
        A = np.array([[float(Fr(str(img[i, j]))) for j in range(img.ncols())] for i in range(img.nrows())])
        x, *_ = np.linalg.lstsq(A, -vec, rcond=1e-12)
        res = np.linalg.norm(A @ x + vec) / np.linalg.norm(vec)
        print('   jet: |Phi_%d(y)| = %.3e (stage-%d condition of the rounded jet; ~0 expected), |Phi_%d(y)| = %.3e, '
              'relative residual of Phi_%d(y) modulo P(ker B) = %.3e (0 iff the levels <= %d extend to stage %d)'
              % (L - 5, max(abs(float(c)) for c in phi0.values()) if phi0 else 0.0, L - 1, L - 4,
                 np.linalg.norm(vec), L - 4, res, L - 4, L), flush=True)
    out = {'L': L, 'ker': K.ncols(), 'fibre': K.ncols() - top, 'rzf': r_zf, 'nzf': len(zf), 'rzt': r_zt,
           'nzt': len(zt), 'filt': filt}
    if inv:
        for lab, sel in (('invariant', 1), ('odd', 0)):
            idx = [i for i, m in enumerate(allrows) if m[2] >= 1 and (m[1] + m[2]) % 2 == sel]
            rk = lin.sub_rows(img, idx).rank()
            fl = []
            for k in range(1, L - 3):
                ii = [i for i in idx if allrows[i][2] >= k]
                fl.append(lin.sub_rows(img, ii).rank() if ii else 0)
            print('   %s z-type rows: %d, rank %d -> coker %d; filtration %s' % (lab, len(idx), rk, len(idx) - rk, fl),
                  flush=True)
            out[lab] = (len(idx), rk, fl)
    return out


if __name__ == '__main__':
    mode = sys.argv[1]
    Ls = [int(a) for a in sys.argv[2:]]
    seed = int(os.environ.get('SEED', '1'))
    inv = int(os.environ.get('INV', '0'))
    rng = random.Random(seed)
    if os.environ.get('J2'):
        j2 = tuple(Fr(x) for x in os.environ['J2'].split(','))
    else:
        j2 = tuple(Fr(rng.randint(-9, 9), rng.randint(1, 7)) for _ in range(5))
        if inv:
            j2 = (Fr(0), j2[1], Fr(0), j2[3], j2[4])
    assert not inv or (j2[0] == 0 and j2[2] == 0), 'INV needs P = u11 = 0'
    target = None
    if os.environ.get('J4'):
        j2, target = load_m36(os.environ['J4'], int(os.environ.get('DIG', '30')))
        print('M36 jet %s, 2-jet rounded to %s digits: %s' % (os.environ['J4'], os.environ.get('DIG', '30'),
                                                              ', '.join('%.6f' % float(x) for x in j2)))
    for L in Ls:
        run(L, mode, j2, seed, inv, target, full=target if os.environ.get('FULL') else None)
    print('done (%.1fs)' % (time.time() - T0), flush=True)
