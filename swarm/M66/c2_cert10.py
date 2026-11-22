# Last updated 2026-11-22 04:50 by M66 (Claude Fable 5.2)
"""M66 c2: interval certificate that the 6-jet of a certified real stage-9 jet of M36 does not extend to stage 10.

Input: `swarm/M36/runs/real_jet9_{a,ell}.json` (M36 Theorems 4, 4': a stage-9 jet y* exists in the box
|x_i - x0_i| <= 1e-40 lam^(level_i - 1) around the stored decimals x0; `swarm/M36/cert9.py`).
Argument (result.md Sec. C): (1) the stage-9 jets over the 6-jet of y* are y* + ker B, B the linear block of levels
7-9 (M36 Lemma 1), and Phi_6 is affine on it; (2) ker B contains the 23 named directions of engine G1 for every
4-jet, whose columns have no coefficient with z-exponent >= 4 (exact symbolic identities, `a3_structure.py`), and
dim ker B = 23 on the whole box: rank B >= 440 by a 440 x 440 block M0 at the stored point with
||M0^-1||_inf * ||M(x) - M0||_inf < 1 for all x in the box (ball arithmetic for M0^-1, exact derivative bounds);
(3) hence [z^a.. with z-exponent >= 4] Phi_6 is constant on y* + ker B, and its enclosure on the box excludes 0.
Uses a UNIFORM absolute radius R = 1.01e-40 lam^8 >= every box radius.
usage: swarm/sw run M66 swarm/M66/c2_cert10.py swarm/M36/runs/real_jet9_a.json
"""
import sys
import json
import time
from fractions import Fraction as Fr
from decimal import Decimal
import numpy as np
sys.path.insert(0, 'swarm/M66/prior')
import general_pooled as gp
from flint import arb, arb_mat, fmpq_mat, fmpq, ctx as fctx

fctx.prec = 600
t0 = time.time()
src = sys.argv[1]
d = json.load(open(src))
key = lambda s_: tuple(int(v) for v in s_.split(','))
chi0 = {key(k): Fr(Decimal(v.strip())) for k, v in d['chi'].items()}
u0 = [{key(k): Fr(Decimal(v.strip())) for k, v in w.items()} for w in d['u']]
chi0 = {m: c for m, c in chi0.items() if c}
u0 = [{m: c for m, c in w.items() if c} for w in u0]
# lam as in cert9.py (level of a chi coefficient = degree, of a u coefficient = degree + 1)
prof = []
for n in range(2, 10):
    vals = [abs(float(c)) for m, c in chi0.items() if sum(m) == n]
    for w in u0:
        vals += [abs(float(c)) for m, c in w.items() if sum(m) == n - 1]
    prof.append(max(vals))
lam = float(np.exp(np.polyfit(np.arange(2, 10) - 1, np.log(prof), 1)[0]))
R = 1.01e-40 * max(lam, 1.0) ** 8
print('jet %s: lam = %.4f, uniform absolute radius R = %.3e (contains the Krawczyk box of cert9.py)' % (src, lam, R))
assert R < 1e-25

# ---------------------------------------------------------------- (3) Phi_6 on the box, ball arithmetic
RB = arb(0, R)


def ball(c, exact=False):
    v = arb(c.numerator) / arb(c.denominator)
    return v if exact else v + RB


# exact entries of the normal form: level 1 and chi_xz = 1, chi_yz = 0 (cert9.py: fixed_mask('k'))
EX_CHI = {(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 0, 1), (0, 1, 1)}
EX_U = [{(0, 0, 0)}, {(0, 0, 0)}, {(0, 0, 0)}]
achi = {m: ball(c, m in EX_CHI) for m, c in chi0.items()}
au = [{m: ball(c, m in EX_U[i]) for m, c in w.items()} for i, w in enumerate(u0)]


def a_pd(p, i):
    r = {}
    for m, a in p.items():
        if m[i]:
            k = list(m)
            k[i] -= 1
            r[tuple(k)] = a * m[i]
    return r


def a_mul(p, q, dmax):
    r = {}
    for m, a in p.items():
        sm = sum(m)
        for n_, b in q.items():
            if sm + sum(n_) > dmax:
                continue
            k = (m[0] + n_[0], m[1] + n_[1], m[2] + n_[2])
            if k in r:
                r[k] += a * b
            else:
                r[k] = a * b
    return r


def a_add(*ps):
    r = {}
    for p in ps:
        for m, a in p.items():
            r[m] = r[m] + a if m in r else a
    return r


Bv = [a_pd(achi, i) for i in range(3)]
F = a_add(*[a_mul(b, b, 9) for b in Bv])
gF = [a_pd(F, i) for i in range(3)]
ugF = a_add(*[a_mul(au[i], gF[i], 8) for i in range(3)])
deg8 = {m: c for m, c in ugF.items() if sum(m) == 8}
phi6 = a_add(*[a_pd(a_pd(deg8, i), i) for i in range(3)])
deg7 = {m: c for m, c in ugF.items() if sum(m) == 7}
phi5 = a_add(*[a_pd(a_pd(deg7, i), i) for i in range(3)])
m5 = max(abs(c.mid()) + c.rad() for c in phi5.values())
print('control: |Phi_5| on the box <= %s (the stage-9 condition; ~0)' % m5.str(5))
tops = [(0, 0, 6), (1, 0, 5), (0, 1, 5), (2, 0, 4), (1, 1, 4), (0, 2, 4)]
nz = []
for m in tops:
    v = phi6[m]
    excl = not v.contains(0)
    nz.append(excl)
    print('   [x^%d y^%d z^%d] Phi_6 on the box = %s   excludes 0: %s' % (m[0], m[1], m[2], v.str(25), excl))
print('ball evaluation done (%.0fs)' % (time.time() - t0), flush=True)

# ---------------------------------------------------------------- (2) rank of the block B on the box
L = 10
lv = [7, 8, 9]
unk = [e for k in lv for e in gp.unknowns(k)]
# B at an EXACT rational solution x1 of the equations of levels <= 4 next to the stored point x0 (levels 3, 4 re-solved
# with the stored values as free coordinates): on solutions the kernel has dimension >= 23 (the named directions), at
# the stored point itself (not an exact solution) it is smaller.  Both the box and y* lie within R1 of x1.
import io
import contextlib
import random
P_ = -2 * chi0.get((2, 0, 0), Fr(0))
j2 = (P_, chi0.get((1, 1, 0), Fr(0)), u0[0].get((1, 0, 0), Fr(0)), u0[0].get((0, 1, 0), Fr(0)),
      u0[1].get((1, 0, 0), Fr(0)))
assert chi0.get((0, 2, 0), Fr(0)) == P_ / 2 and u0[1].get((0, 1, 0), Fr(0)) == -j2[2], 'stored 2-jet not in normal form'
with contextlib.redirect_stdout(io.StringIO()):
    x1chi, x1u = gp.background(j2, random.Random(1), 0, target=(chi0, u0))
bchi = {m: c for m, c in x1chi.items() if sum(m) <= 3}
bu = [{m: c for m, c in w.items() if sum(m) <= 2} for w in x1u]
dx = max([abs(bchi.get(m, 0) - chi0.get(m, 0)) for m in set(bchi) | {m for m in chi0 if sum(m) <= 3}]
         + [abs(bu[i].get(m, 0) - u0[i].get(m, 0)) for i in range(3) for m in set(bu[i]) | {m for m in u0[i] if sum(m) <= 2}])
R1 = R + float(dx) * 1.01
print('exact solution x1 of levels <= 4 next to the stored point: max |x1 - x0| on levels <= 3 = %.2e; R1 = %.3e'
      % (float(dx), R1), flush=True)
bcols = []
for e in unk:
    f, w = gp.unit(e)
    bcols.append(gp.rows(gp.linres(bchi, bu, f, w), lv))
bkeys = sorted(set().union(*[set(c) for c in bcols]))
lin = gp.Lin('exact')
Bm = lin.mat(bcols, bkeys)
Rr, rk = Bm.rref()
print('B at x1: %d x %d, exact rank %d (kernel %d) (%.0fs)' % (Bm.nrows(), Bm.ncols(), rk,
                                                                          Bm.ncols() - rk, time.time() - t0), flush=True)
assert rk == len(unk) - 23
pc = [next(j for j in range(Bm.ncols()) if Rr[i, j] != 0) for i in range(rk)]
Bt = fmpq_mat(len(pc), Bm.nrows())
for a, j in enumerate(pc):
    for i in range(Bm.nrows()):
        Bt[a, i] = Bm[i, j]
Rt, rk2 = Bt.rref()
assert rk2 == rk
pr = [next(j for j in range(Bt.ncols()) if Rt[i, j] != 0) for i in range(rk)]
M0 = arb_mat(rk, rk)
for a, i in enumerate(pr):
    for b, j in enumerate(pc):
        v = Fr(str(Bm[i, j]))
        if v:
            M0[a, b] = arb(v.numerator) / arb(v.denominator)
Minv = M0.inv()
N = max(sum((abs(Minv[a, b].mid()) + Minv[a, b].rad()) for b in range(rk)) for a in range(rk))
print('||M0^-1||_inf <= %s (ball arithmetic, %d bits) (%.0fs)' % (N.str(6), fctx.prec, time.time() - t0), flush=True)
# derivative bound: B is affine in the background coefficients of levels 2, 3 (level 1 is exact);
# ||M(x) - M0||_inf <= R * max over rows of sum over columns and background coefficients |dB/dx_i|
rowset = {bkeys[i]: a for a, i in enumerate(pr)}
colset = {j: b for b, j in enumerate(pc)}
rowsum = [Fr(0)] * rk
bgmons = [('chi', m) for dd in (2, 3) for m in gp.monos(dd)] + [('u%d' % i, m) for i in range(3) for dd in (1, 2)
                                                                  for m in gp.monos(dd)]
for nm, m in bgmons:
    c1 = {m: Fr(1)} if nm == 'chi' else {}
    u1 = [{}, {}, {}]
    if nm != 'chi':
        u1[int(nm[1])] = {m: Fr(1)}
    for j, e in enumerate(unk):
        if j not in colset:
            continue
        f, w = gp.unit(e)
        for k, v in gp.rows(gp.linres(c1, u1, f, w), lv).items():
            if k in rowset:
                rowsum[rowset[k]] += abs(v)
dmax = max(rowsum)
bound = arb(dmax.numerator) / arb(dmax.denominator) * arb(R1) * N
okrank = bool(bound < 1)
print('max row sum of |dB/dx| = %s; ||M0^-1|| * R1 * that <= %s  ->  rank B = %d on the box: %s (%.0fs)'
      % (float(dmax), bound.str(6), rk, okrank, time.time() - t0))
print('VERDICT: %s' % ('the 6-jet of the certified stage-9 jet does NOT extend to stage 10 '
                       '(a z^>=4 coefficient of Phi_6 excludes 0 on the box; fibre = the 23 named directions)'
                       if (okrank and any(nz)) else 'NOT CERTIFIED'))
