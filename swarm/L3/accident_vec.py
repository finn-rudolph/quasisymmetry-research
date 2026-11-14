"""Structure of the accident kernel vector: its degree N-1 part, and the (N-2)-th partials (linear forms) of
each component, to see whether it is a power of one linear form (a characteristic covector).
usage: P1_PRIME=101 accident_vec.py N c1 c2 c3 c4 f0 R0 Z0
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np, itertools, math
from serp import P, inv_mod
from rigid_rank import load_lin, build_matrix, rref_mod_p
from seed import solovev_seed
from topblock import top_block

def nullspace_mod_p(A):
    r, piv, R = rref_mod_p(A.copy())
    n = A.shape[1]
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-R[i, f]) % P
        basis.append(v)
    return np.array(basis)

N = int(sys.argv[1]); par = sys.argv[2:]
lin_fun, keys = load_lin()
if par[0] == 'gs':   # gs SEED slot idx value : random GS jet as in gs_scan.py
    from gs_seed import gs_seed
    rng = np.random.default_rng(int(par[1])); r = lambda: int(rng.integers(1, P))
    base = [r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r()], [r(), r()], r()]
    slot, idx, val = int(par[2]), int(par[3]), int(par[4])
    if isinstance(base[slot], list): base[slot][idx] = val
    else: base[slot] = val
    bg = gs_seed(N + 4, *base)
else:
    bg = solovev_seed(N + 4, *par[:7], verbose=False)
M, cols = build_matrix(bg, N, lin_fun, keys)
Q = top_block(M, N, cols)
nc = len(cols)
deg = np.array([sum(c) for c in cols] * 2)
csel = np.nonzero(deg >= N - 1)[0]
K = nullspace_mod_p(Q)
print('dim ker Q =', len(K))
# degree N-1 parts
low = np.array([k[np.nonzero(deg[csel] == N - 1)[0]] for k in K])
rk, _, _ = rref_mod_p(low.copy())
print('rank of degree N-1 parts of kernel:', rk)
# take the kernel vector with nonzero degree N-1 part
vi = [i for i in range(len(K)) if np.any(low[i])]
v = K[vi[0]]
full = np.zeros(2 * nc, dtype=np.int64); full[csel] = v
mon = [cols[c] for c in range(nc)]
for comp, name in ((0, 'dE'), (1, 'dF')):
    coef = {mon[c]: int(full[comp * nc + c]) for c in range(nc) if sum(mon[c]) == N - 1 and full[comp * nc + c]}
    # (N-2)-th partials -> linear forms: for each multi-index alpha with |alpha| = N-2, d^alpha p = sum_i c_{alpha+e_i} (alpha+e_i)! x_i
    forms = []
    for al in itertools.product(range(N - 1), repeat=3):
        if sum(al) != N - 2: continue
        f = []
        for i in range(3):
            m = list(al); m[i] += 1; m = tuple(m)
            c = coef.get(m, 0)
            f.append(c * math.prod(math.factorial(x) for x in m) % P)
        forms.append(f)
    F = np.array(forms, dtype=np.int64) % P
    r, piv, R = rref_mod_p(F.copy())
    print(f'{name}: {len(coef)} monomials; span of (N-2)-th partials has dim {r}; first row (psi,s,t): {R[0].tolist() if r else None}')
g = lambda k: int(bg[k].a[0, 0]) % P
b, bp, bt, w, C, pp, E, Fv = g('b'), g('b_p'), g('b_t'), g('w'), g('C'), g('P'), g('E'), g('F')
num = (-bt * C) % P
den = (2 * b * pp + b * bp - bt * w) % P
print('grad_perp P covector ratio s/psi:', num * inv_mod(den) % P if den else None)
H = (b + Fv * Fv) * inv_mod(E) % P
xs = R0 = None
# isotropy of xi = dpsi + x ds:  E + 2 F x + H x^2
for x in range(P):
    if (E + 2 * Fv * x + H * x * x) % P == 0:
        print('isotropic ratio s/psi:', x)
