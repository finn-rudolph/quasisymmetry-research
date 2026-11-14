"""Fibre of SymFlat3 over the 2-jet of a GS (symmetric) jet: s-independent 3-jets with the same 2-jet that satisfy
the flatness equations to the orders that involve only the 3-jet (second-order Ricci numerators to degree 1,
Raychaudhuri to degree 2).  The 3rd-order coefficients enter affinely: fibre = ker R.  Compare with the directions
of the GS family itself, and scan for top-block accidents (dim ker Q_4 >= 6) along random lines of the fibre.
usage: P1_PRIME=101 symflat3.py nlines [seed]
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
import pickle
import numpy as np
import sympy as sp
from serp import Ser, P, inv_mod
from rigid_rank import load_lin, build_matrix, rref_mod_p
from topblock import top_block
from gs_seed import gs_seed

nlines = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
n = 8
N = 4
lin_fun, keys = load_lin()
with open('swarm/P1/linop.pkl', 'rb') as fh:
    dat = pickle.load(fh)
names = dat['syms']
numf = sp.lambdify([sp.Symbol(nm) for nm in names], dat['num'], modules=[{}], cse=True)


def bg_from(E, F, b, w0, C, Pp):
    w = w0 + (b.d(0) + Pp).integ(1)
    z = Ser.const(0, n)
    return {'E': E, 'E_p': E.d(0), 'E_s': z, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': z, 'E_pt': E.d(0).d(1),
            'E_ss': z, 'E_st': z, 'E_tt': E.d(1).d(1),
            'F': F, 'F_p': F.d(0), 'F_s': z, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': z, 'F_pt': F.d(0).d(1),
            'F_ss': z, 'F_st': z, 'F_tt': F.d(1).d(1),
            'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
            'w': w, 'w_p': w.d(0), 'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0), 'P': Pp, 'P_p': Pp.d(0)}


par = [r(), r(), [r(), r(), r(), r()], [r(), r(), r(), r()], [r(), r(), r()], [r(), r(), r()], r()]
g = gs_seed(n, *par)
base = {k: Ser(g[k].a.copy(), n) for k in ('E', 'F', 'b', 'C', 'P')}
w0 = Ser(g['w'].a.copy(), n); w0.a[:, 1:] = 0
assert all((bg_from(base['E'], base['F'], base['b'], w0, base['C'], base['P'])[k] - g[k]).is_zero(n - 3) for k in ('w', 'w_p'))
# 15 third-order coordinates: E,F,b at (3,0),(2,1),(1,2),(0,3); w0 psi^3? (w enters via w,w_p: 1-jet of w_p needs w_pp -> psi^2 coeff)
coords = [(k, (i, 3 - i)) for k in ('E', 'F', 'b') for i in range(4)] + [('w0', (2, 0)), ('C', (3, 0)), ('P', (2, 0))]


def make(theta):
    S = {k: Ser(v.a.copy(), n) for k, v in base.items()}
    ww = Ser(w0.a.copy(), n)
    for th, (k, ij) in zip(theta, coords):
        tgt = ww if k == 'w0' else S[k]
        tgt.a[ij] = (tgt.a[ij] + th) % P
    return bg_from(S['E'], S['F'], S['b'], ww, S['C'], S['P'])


def residual(bg):
    res = numf(*[bg[nm] for nm in names])
    out = []
    for m in range(6):
        a = res[m].a
        if m < 5:
            out += [a[0, 0], a[1, 0], a[0, 1]]
        else:
            out += [a[0, 0], a[1, 0], a[0, 1], a[2, 0], a[1, 1], a[0, 2]]
    return np.array(out, dtype=np.int64) % P


r0 = residual(make([0] * 15))
print('residual at GS jet (should be 0):', int(np.count_nonzero(r0)))
R = np.zeros((len(r0), 15), dtype=np.int64)
for j in range(15):
    e = [0] * 15; e[j] = 1
    R[:, j] = (residual(make(e)) - r0) % P
    e[j] = 2   # affinity check
    assert np.all((residual(make(e)) - r0 - 2 * R[:, j]) % P == 0), 'not affine'
rk, piv, Rr = rref_mod_p(R.copy())
print('linear conditions on the 15 third-order coordinates: rank', rk, '-> fibre dim', 15 - rk)
# kernel basis
free = [c for c in range(15) if c not in piv]
Kb = []
for f in free:
    v = np.zeros(15, dtype=np.int64); v[f] = 1
    for i, pc in enumerate(piv):
        v[pc] = (-Rr[i, f]) % P
    Kb.append(v)
Kb = np.array(Kb)


def kerQ(bg):
    M, cols = build_matrix(bg, N, lin_fun, keys)
    Q = top_block(M, N, cols)
    rk, _, _ = rref_mod_p(Q.copy())
    return Q.shape[1] - rk


print('dim ker Q_4 at GS jet:', kerQ(make([0] * 15)))
# GS directions: change 3rd-order Cauchy data / profile derivative and see the induced 3rd-order coordinate change
for lab, sl, idx in (('g_2', 3, 2), ('f_3', 2, 2), ('p1', 4, 1), ('q1', 5, 1), ('g_3', 3, 3), ('f_4', 2, 3)):
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[sl][idx] = (pp[sl][idx] + 1) % P
    g2 = gs_seed(n, *pp)
    same2 = all(((g2[k].a - base[k].a) % P)[np.add.outer(np.arange(n + 1), np.arange(n + 1)) <= 2].sum() == 0 for k in ('E', 'F', 'b'))
    d = np.array([(g2[k].a[ij] - (w0.a[ij] if k == 'w0' else base[k].a[ij])) % P if k != 'w0' else (g2['w'].a[ij] - w0.a[ij]) % P
                  for k, ij in coords], dtype=np.int64)
    inker = not np.any(R.dot(d) % P)
    print(f'GS direction {lab}: same 2-jet {same2}, 3rd-order change in fibre {inker}, nonzero coords {int(np.count_nonzero(d))}')
for L in range(nlines):
    c = rng.integers(0, P, size=len(Kb))
    dirv = (c[:, None] * Kb).sum(0) % P
    hits = []
    for t in range(P):
        k = kerQ(make(list(t * dirv % P)))
        if k != 5:
            hits.append((t, k))
    print(f'line {L} in fibre: values with dim ker Q_4 != 5: {hits}', flush=True)
