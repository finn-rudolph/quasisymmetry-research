# Last updated 2026-11-22 01:12 by M66 (Claude Fable 5.2)
"""M66 a4: second-engine check of the named fibre columns at random rational general 4-jets.

Engine G1 (`m66lib.py`, named directions, particular solutions + compensations) against the pooled engine of the
prior-art check (`prior/general_pooled.py`: kernel of the whole linear block of levels L-3..L-1, no named directions,
dict polynomials with Fractions; only the python-flint linear algebra is shared).
At each point: the background of G1 (levels <= 4) is handed to the pooled engine as its 4-jet; then
  rank(pooled z-type image) = 7 = rank(G1's nine columns) = rank of both together        (equal spans);
  the 11 functionals that depend on the 2-jet only kill the pooled image:
      [Z^6], [x Z^5], [y Z^5], [x^2 Z^4], [x y Z^4], [y^2 Z^4];  Lap_2 p_3 (2);  Lap_2 p_2 + 12 (lam . grad) p_3 (3);
  negative controls: lambda replaced by lambda + 1 fails; one column perturbed raises the rank.
usage: swarm/sw run M66 swarm/M66/a4_crosscheck.py [L] [seed]
"""
import sys
import time
import random
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/M66/prior')
import general_pooled as gp
from flint import fmpq_mat, fmpq
from m66lib import *

t0 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
n = L - 2
rng = random.Random(seed)


def rr():
    v = Fr(rng.randint(-9, 9), rng.randint(1, 7))
    return v if v else Fr(1, 3)


j2v = [rr() for _ in range(5)]
t3v = [rr() for _ in range(8)]
w4v = [rr() for _ in range(9)]
E = Engine(n + 1, verbose=False, j2=[cst(v) for v in j2v], sub3=[cst(v) for v in t3v], sub4=[cst(v) for v in w4v])
dirs = level_dirs(E, n)
dirs.update(x_dirs(E, n - 1))
cols = {k: E.dPsi(d, n - 2) for k, d in dirs.items()}
print('G1: nine numeric columns at 2-jet (P,h,u11,u12,u21) = %s (%.1fs)' % (', '.join(str(v) for v in j2v),
                                                                              time.time() - t0), flush=True)


def num(p):
    d = p.to_dict()
    assert all(not any(e) for e in d) or not d
    return Fr(str(d[(0,) * NV])) if d else Fr(0)


def topoly(f):
    return {e[:3]: Fr(str(c)) for e, c in f.to_dict().items()}


chi_t = topoly(E.bg[0])
u_t = [topoly(c) for c in E.bg[1]]
# ---- pooled engine with this background
chi, u = gp.background(tuple(j2v), rng, 0, target=(chi_t, u_t))
for m in set(chi) | set(chi_t):
    assert chi.get(m, 0) == chi_t.get(m, 0), 'pooled background differs (chi)'
for i in range(3):
    for m in set(u[i]) | set(u_t[i]):
        assert u[i].get(m, 0) == u_t[i].get(m, 0), 'pooled background differs (u)'
lv = [L - 3, L - 2, L - 1]
unk = [e for k in lv for e in gp.unknowns(k)]
B = gp.pgrad(chi)
F = gp.pdot(B, B)
gF = gp.pgrad(F)
bcols, pcols = [], []
for e in unk:
    f, w = gp.unit(e)
    bcols.append(gp.rows(gp.linres(chi, u, f, w), lv))
    b = gp.pgrad(f)
    raw = gp.padd(gp.pdot(w, gF), gp.pdot(u, gp.pgrad(gp.psc(2, gp.pdot(B, b)))))
    pcols.append(gp.degpart(gp.plap(gp.degpart(raw, L - 2)), L - 4))
bkeys = sorted(set().union(*[set(c) for c in bcols]))
allrows = gp.monos(L - 4)
lin = gp.Lin('exact')
K = lin.kernel(lin.mat(bcols, bkeys))
img = lin.mat(pcols, allrows) * K
zt = [i for i, m in enumerate(allrows) if m[2] >= 1]
ztm = [allrows[i] for i in zt]
imz = lin.sub_rows(img, zt)
r_pool = imz.rank()
print('pooled: ker %d, z-type image rank %d of %d rows (%.1fs)' % (K.ncols(), r_pool, len(zt), time.time() - t0),
      flush=True)
names = list(cols)
Mg = fmpq_mat(len(zt), len(names))
for j, k in enumerate(names):
    for i, m in enumerate(ztm):
        v = num(cols[k].get(m, ZERO))
        Mg[i, j] = fmpq(v.numerator, v.denominator)
r_g1 = Mg.rank()
both = fmpq_mat(len(zt), imz.ncols() + len(names))
for i in range(len(zt)):
    for j in range(imz.ncols()):
        both[i, j] = imz[i, j]
    for j in range(len(names)):
        both[i, imz.ncols() + j] = Mg[i, j]
r_both = both.rank()
ok = (r_pool == 7 and r_g1 == 7 and r_both == 7)
print('rank pooled %d, rank G1 %d, rank of both together %d  -> equal spans: %s' % (r_pool, r_g1, r_both, ok))
# control: perturb one entry of G1's X1 column
Mc = fmpq_mat(both)
irow = ztm.index((0, L - 7, 3))      # the y^(L-7) Z^3 row: breaks the harmonicity of p_3 (x^(L-5) Z would not: it is in the image)
Mc[irow, imz.ncols() + names.index('X1')] = Mc[irow, imz.ncols() + names.index('X1')] + 1
ctl = Mc.rank() == 8
print('control (the y^%d Z^3 entry of X1 changed by 1): rank %d -> %s' % (L - 7, Mc.rank(), ctl))
ok &= ctl
# ---- the eleven 2-jet functionals on the pooled image
P_, h_, u11_, u12_, u21_ = j2v
lam = (-P_ + 2 * u11_, h_ + (u12_ + u21_))      # lambda = eta + 2 sigma = (2 u11 - P) + i (h + 2 s2)
d = L - 4


def functionals(lam):
    fl = []
    for c in range(4, d + 1):                       # all coefficients with z-exponent >= 4
        for m in ztm:
            if m[2] == c:
                fl.append({m: Fr(1)})
    # Lap_2 p_3: coefficient of x^a y^b (a + b = d - 5) is (a+2)(a+1) p3[a+2, b] + (b+2)(b+1) p3[a, b+2]
    for a in range(d - 5, -1, -1):
        b = d - 5 - a
        fl.append({(a + 2, b, 3): Fr((a + 2) * (a + 1)), (a, b + 2, 3): Fr((b + 2) * (b + 1))})
    # Lap_2 p_2 + 12 (lam_r d_x + lam_i d_y) p_3: coefficient of x^a y^b (a + b = d - 4)
    for a in range(d - 4, -1, -1):
        b = d - 4 - a
        f = {(a + 2, b, 2): Fr((a + 2) * (a + 1)), (a, b + 2, 2): Fr((b + 2) * (b + 1))}
        f[(a + 1, b, 3)] = f.get((a + 1, b, 3), 0) + 12 * lam[0] * (a + 1)
        f[(a, b + 1, 3)] = f.get((a, b + 1, 3), 0) + 12 * lam[1] * (b + 1)
        fl.append(f)
    return fl


def kills(fl):
    idx = {m: i for i, m in enumerate(ztm)}
    bad = 0
    for f in fl:
        row = fmpq_mat(1, len(ztm))
        for m, v in f.items():
            row[0, idx[m]] = fmpq(Fr(v).numerator, Fr(v).denominator)
        if (row * imz).rank() != 0:
            bad += 1
    return len(fl), bad


nf, bad = kills(functionals(lam))
print('2-jet functionals (all Z^>=4 coefficients; Lap_2 p_3; Lap_2 p_2 + 12 lam.grad p_3): %d, of which %d fail on the '
      'pooled image' % (nf, bad))
ok &= bad == 0
nf2, bad2 = kills(functionals((lam[0] + 1, lam[1])))
print('control (lambda + 1): %d fail' % bad2)
ok &= bad2 > 0
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
