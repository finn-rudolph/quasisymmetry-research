"""At an exact accident jet J0 of a general axisymmetric equilibrium (mod p):
 (a) Lambda(delta) = [dM_6(delta) a] mod im M_6(J0) and mod im Q_6(J0) for ALL directions delta tangent to Sym
     (every GS parameter, exact eps-derivatives via dual numbers, plus the gauge s -> s + alpha(psi),
     t -> t + beta(psi)): ranks of Lambda and Lambda_Q on T Sym.
 (b) T SymFlat5 (s-independent 5-jets satisfying the 2D flatness equations to degree 3 / Raychaudhuri 4) versus
     T Sym5 (span of the same directions): equal dimension => SymFlat5 = Sym5 near J0.
usage: tangent.py [seed]
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from mlib import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
n, N = 10, 6
par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]
if os.environ.get('ISO2'):
    # isodynamic-type point: b_t = b_tt = 0 at x0 (isotype.py's sequential affine solves) instead of a g_2-accident
    def solve(par, k, slot):
        vals = []
        for v in (0, 1, 2):
            pp = [list(x) if isinstance(x, list) else x for x in par]; pp[slot[0]][slot[1]] = v
            vals.append(int(gs_seed(k + 3, *pp)['b'].a[0, k]) % P)
        a0, a1, a2 = vals
        assert (a2 - 2 * a1 + a0) % P == 0
        pp = [list(x) if isinstance(x, list) else x for x in par]
        pp[slot[0]][slot[1]] = (-a0) * inv_mod((a1 - a0) % P) % P
        return pp
    par = solve(solve(par, 1, (2, 1)), 2, (3, 2))
    msg = 'isodynamic-type point b_t = b_tt = 0'
else:
    par, msg = find_accident(par)
print('p =', P, '|', msg, flush=True)
J0 = gs_seed(n, *par)
M0, cols = M_of(J0, N)
dg = coldeg(cols)
K = nullspace(M0)
rk0 = M0.shape[1] - len(K)
print(f'M_6 at J0: rank {rk0}, kernel {len(K)}; kernel degrees present:',
      sorted({int(d) for v in K for d in dg[np.nonzero(v)[0]]}), flush=True)
# a = kernel vector with a degree-5 part (the accident vector), S_6 = kernel vectors living in degree 6 only
low = [v for v in K if np.any(v[dg <= 5])]
proj5 = rank(np.array([v[dg <= 5] for v in K]))
print('dim of projection of ker M_6 on degrees <= 5:', proj5, '(1 = one accident vector mod S_6)', flush=True)
assert proj5 == 1
a = low[0]
print('accident vector: lowest degree', int(dg[np.nonzero(a)[0]].min()), flush=True)
topc = np.nonzero(dg >= 5)[0]
Q0 = M0[:, topc]
rkQ = rank(Q0)


def gauge_dual(base, kind, k):
    """eps-part = gauge variation alpha = psi^k (kind 'a') or beta = psi^k (kind 'b')."""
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


dirs = [('R0', 0, None), ('Z0', 1, None), ('f0', 6, None)]
dirs += [(f'f{k + 1}', 2, k) for k in range(8)] + [(f'g{k}', 3, k) for k in range(8)]
dirs += [(f'p{k}', 4, k) for k in range(6)] + [(f'q{k}', 5, k) for k in range(6)]
base = {k: J0[k] for k in ('E', 'F', 'b', 'w', 'C', 'P')}
duals = []
for lab, sl, ix in dirs:
    dpar = [list(x) if isinstance(x, list) else x for x in par]
    if ix is None:
        dpar[sl] = (par[sl], 1)
    else:
        dpar[sl][ix] = (par[sl][ix], 1)
    duals.append((lab, dgs_seed(n, *dpar)))
for k in range(1, 7):
    duals.append((f'alpha{k}', gauge_dual(base, 'a', k)))
for k in range(0, 7):
    duals.append((f'beta{k}', gauge_dual(base, 'b', k)))
V = []
for lab, d in duals:
    Mv, M1, _ = dM_of(full_bg(d, n), N)
    assert np.array_equal(Mv % P, M0 % P), lab
    V.append(M1.dot(a) % P)
V = np.array(V).T
rL = rank(np.hstack([M0, V])) - rk0
rLQ = rank(np.hstack([Q0, V])) - rkQ
print(f'(a) rank of Lambda on T Sym (mod im M0): {rL};  rank of Lambda_Q (mod im Q0): {rLQ}', flush=True)
nzL = [lab for (lab, _), j in zip(duals, range(V.shape[1])) if rank(np.hstack([M0, V[:, j:j + 1]])) > rk0]
print('    directions with Lambda != 0:', nzL, flush=True)

# (b) tangent spaces of SymFlat5 and Sym5 in the coordinates (E,F: deg<=5; b: deg<=6; w0, C, P: psi-jets)
coords = [('E', (i, j)) for i in range(6) for j in range(6 - i)] + [('F', (i, j)) for i in range(6) for j in range(6 - i)]
coords += [('b', (i, j)) for i in range(7) for j in range(7 - i)] + [('w0', (k, 0)) for k in range(6)]
coords += [('C', (k, 0)) for k in range(7)] + [('P', (k, 0)) for k in range(6)]
w0 = Ser(J0['w'].a.copy(), n); w0.a[:, 1:] = 0


def coord_vec(d):
    """coordinates of the eps-part of a dual background d (E, F, b, w, C, P)."""
    out = []
    for key, ij in coords:
        if key == 'w0':
            out.append(int(d['w'].b[ij]))
        else:
            out.append(int(d[key].b[ij]))
    return np.array(out, dtype=np.int64) % P


def eq_rows(res):
    out = []
    for m in range(6):
        dmax = 4 if m == 5 else 3
        out += [int(res[m].b[i, j]) for i in range(dmax + 1) for j in range(dmax + 1 - i)]
    return np.array(out, dtype=np.int64) % P


Jac = []
for key, ij in coords:
    S = {k: DSer.lift(base[k]) for k in ('E', 'F', 'b', 'C', 'P')}
    ww0 = DSer.lift(w0)
    tgt = ww0 if key == 'w0' else S[key]
    tgt.b[ij] = 1
    S['w'] = ww0 + (S['b'].d(0) + S['P']).integ(1)
    res = NUMF(*[full_bg(S, n)[nm] for nm in NAMES])
    Jac.append(eq_rows(res))
Jac = np.array(Jac).T
rJ = rank(Jac)
# scaling u -> lam u: f -> lam^k f(psi/lam): delta f = k f - psi f_psi with k = 2 (E), 0 (F, b), 1 (C), -1 (w, P)
psi_s = Ser.var(0, n)
sc = {}
for key, kk in (('E', 2), ('F', 0), ('b', 0), ('C', 1), ('w', -1), ('P', -1)):
    f = base[key]
    sc[key] = DSer(f.a.copy(), ((f * (kk % P)) - psi_s * f.d(0)).a, n)
duals.append(('scale', sc))
from dhel import dhel_seed
pit, okp = dhel_seed(n, *par, -2)
assert okp, 'pitch family fails the equilibrium checks'
duals.append(('pitch', pit))
T = np.array([coord_vec(d) for _, d in duals]).T
rT = rank(T)
print(f'(b) coordinates {len(coords)}, equations {Jac.shape[0]} of rank {rJ}: dim T SymFlat5 = {len(coords) - rJ};'
      f' dim span(T Sym5 directions incl. scaling, pitch) = {rT};  Jac.T Sym5 = 0: {not np.any(Jac.dot(T) % P)}', flush=True)
# Lambda on all of T SymFlat5 = ker Jac (only the 3-jet of a direction matters for dM a)
KJ = nullspace(Jac)
VV = []
for kv in KJ:
    S = {k: DSer.lift(base[k]) for k in ('E', 'F', 'b', 'C', 'P')}
    ww0 = DSer.lift(w0)
    for val, (key, ij) in zip(kv, coords):
        if val:
            (ww0 if key == 'w0' else S[key]).b[ij] = int(val)
    S['w'] = ww0 + (S['b'].d(0) + S['P']).integ(1)
    Mv, M1, _ = dM_of(full_bg(S, n), N)
    VV.append(M1.dot(a) % P)
VV = np.array(VV).T
print(f'(c) on T SymFlat5 (dim {len(KJ)}): rank Lambda (mod im M0) {rank(np.hstack([M0, VV])) - rk0}, '
      f'rank Lambda_Q (mod im Q0) {rank(np.hstack([Q0, VV])) - rkQ}', flush=True)
