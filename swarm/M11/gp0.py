"""First-order defects at a grad P = 0 jet (M11).  Exact mod p, P1's M_6 via M6's mlib (dual numbers).
J_c: general GS jet with grad P = 0 at x0 (L3's 'crit' solve: 2p' + b_psi = 0, b_t = 0 via (f_2, g_1)).
K0 = ker M_6(J_c) (expected 11, all of degree >= 5 = top block).  For every tangent direction delta of Sym (31 GS
parameters by dual numbers, gauges alpha_k, beta_k, scaling) and every c in K0: dM(delta) c.
  r_M = rank [M0 | V] - rank M0,  r_Q = rank [Q0 | V] - rank Q0  (V = all dM(delta) c).
r_M = r_Q  <=>  (span of first-order defects) cap im O = 0 in coker Q0 (O = obstructions of lower-degree near-solutions).
Also per random direction delta (the cone): rank [M0 | dM(delta) K0] - rank M0 vs the same mod Q0.
usage: gp0.py seed
"""
import sys, os
sys.path.insert(0, 'swarm/M6')
import numpy as np
from mlib import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 21
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
n, N = 10, 6
par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]


def vals(a, c):
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[2][1] = a
    pp[3][1] = c
    bg = gs_seed(4, *pp)
    return np.array([(2 * int(bg['P'].a[0, 0]) + int(bg['b_p'].a[0, 0])) % P, int(bg['b'].a[0, 1]) % P]), pp


v0, _ = vals(0, 0); v1, _ = vals(1, 0); v2, _ = vals(0, 1)
A = np.array([(v1 - v0) % P, (v2 - v0) % P]).T
det = int((A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]) % P)
di = inv_mod(det)
rhs = (-v0) % P
aa = int((A[1, 1] * rhs[0] - A[0, 1] * rhs[1]) % P * di % P)
cc = int((-A[1, 0] * rhs[0] + A[0, 0] * rhs[1]) % P * di % P)
vv, par = vals(aa, cc)
assert not vv.any()
J0 = gs_seed(n, *par)
M0, cols = M_of(J0, N)
dg = coldeg(cols)
K = nullspace(M0)
rk0 = M0.shape[1] - len(K)
print(f'p = {P}, seed {seed}: grad P = 0 jet; rank M_6 {rk0}, kernel {len(K)}, kernel degrees',
      sorted({int(d) for v in K for d in dg[np.nonzero(v)[0]]}), flush=True)
topc = np.nonzero(dg >= 5)[0]
Q0 = M0[:, topc]
rkQ = rank(Q0)
assert all(not np.any(v[dg < 5]) for v in K), 'kernel not top-supported'
print(f'rank Q0 {rkQ}; dim im O = rank M0 - rank Q0 = {rk0 - rkQ}', flush=True)

dirs = [('R0', 0, None), ('Z0', 1, None), ('f0', 6, None)]
dirs += [(f'f{k + 1}', 2, k) for k in range(8)] + [(f'g{k}', 3, k) for k in range(8)]
dirs += [(f'p{k}', 4, k) for k in range(6)] + [(f'q{k}', 5, k) for k in range(6)]
base = {k: J0[k] for k in ('E', 'F', 'b', 'w', 'C', 'P')}


def gauge_dual(kind, k):
    E, F, b, w, C, Pp = (base[x] for x in ('E', 'F', 'b', 'w', 'C', 'P'))
    psi = Ser.var(0, n)
    zero = Ser.const(0, n)
    if kind == 'a':
        al_p = psi ** (k - 1) * k if k >= 1 else zero
        dE, dF, db, dw = zero, al_p * E, zero, -(al_p * C)
    else:
        be = psi ** k
        be_p = psi ** (k - 1) * k if k >= 1 else zero
        dE, dF, db, dw = -(be * E.d(1)), -(be * F.d(1)), -(be * b.d(1)), -(be_p * b) - be * w.d(1)
    D = lambda s, ds: DSer(s.a.copy(), ds.a.copy(), n)
    return {'E': D(E, dE), 'F': D(F, dF), 'b': D(b, db), 'w': D(w, dw), 'C': DSer.lift(C), 'P': DSer.lift(Pp)}


duals = []
for lab, sl, ix in dirs:
    dpar = [list(x) if isinstance(x, list) else x for x in par]
    if ix is None:
        dpar[sl] = (par[sl], 1)
    else:
        dpar[sl][ix] = (par[sl][ix], 1)
    duals.append((lab, dgs_seed(n, *dpar)))
for k in range(1, 7):
    duals.append((f'alpha{k}', gauge_dual('a', k)))
for k in range(0, 7):
    duals.append((f'beta{k}', gauge_dual('b', k)))
psi_s = Ser.var(0, n)
sc = {}
for key, kk in (('E', 2), ('F', 0), ('b', 0), ('C', 1), ('w', -1), ('P', -1)):
    f = base[key]
    sc[key] = DSer(f.a.copy(), ((f * (kk % P)) - psi_s * f.d(0)).a, n)
duals.append(('scale', sc))
Kmat = np.array(K).T % P                     # 168 x 11
blocks = []
for lab, d in duals:
    Mv, M1, _ = dM_of(full_bg(d, n), N)
    assert np.array_equal(Mv % P, M0 % P), lab
    blocks.append((lab, M1 % P))
V = np.hstack([M1.dot(Kmat) % P for _, M1 in blocks]) % P
rM = rank(np.hstack([M0, V])) - rk0
rQ = rank(np.hstack([Q0, V])) - rkQ
print(f'span of first-order defects: r_M = {rM} (mod im M0), r_Q = {rQ} (mod im Q0); '
      f'dim(D1 cap im O) = {rQ - rM}', flush=True)
for t in range(3):
    co = rng.integers(0, P, size=len(blocks))
    Md = sum(int(c) * M1 for c, (_, M1) in zip(co, blocks)) % P
    Vd = Md.dot(Kmat) % P
    a1 = rank(np.hstack([M0, Vd])) - rk0
    a2 = rank(np.hstack([Q0, Vd])) - rkQ
    print(f'  random direction {t}: rank of [dQ(delta) K0] mod im M0 {a1}, mod im Q0 {a2}', flush=True)
