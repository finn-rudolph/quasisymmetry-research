"""Gap G2 / Prop C (ii) at an exact accident over a large prime.
1. random GS jet mod P; parameter t = g_3 (coefficient of (sigma-R0^2)^3 in Phi_Z(sigma, Z0)): Q_4 is affine in t?
2. find t* with dim ker Q_4 = 6 (roots of a fixed 45-minor, interpolated in t)
3. at t*: M_6(t) = M0 + (t-t*) M1 + ...; entries interpolated in t; m = 1 <=> dim ker [[M0,0],[M1,M0]] = 6 + 5.
usage: g2check.py [SEED]
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import sympy as sp
from gs_seed import gs_seed, P, inv_mod
from rigid_rank import load_lin, build_matrix, rref_mod_p
from topblock import top_block

lin_fun, keys = load_lin()
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
SLOT, IDX = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (3, 3)
r = lambda: int(rng.integers(1, P))
base = [r(), r(), [r(), r(), r(), r()], [r(), r(), r(), 0], [r(), r()], [r(), r()], r()]

def mats(t, N, n=None):
    par = [list(x) if isinstance(x, list) else x for x in base]
    par[SLOT][IDX] = int(t) % P
    bg = gs_seed((n or N + 4), *par)
    M, cols = build_matrix(bg, N, lin_fun, keys)
    return M, cols

def interp_matrix(N, ts, deg):
    """entries of M_N as polynomials in t (degree <= deg), Lagrange interpolation mod P on ts; returns coeff list."""
    Ms = [mats(t, N)[0] for t in ts[:deg + 1]]
    V = np.array([[pow(int(t), k, P) for k in range(deg + 1)] for t in ts[:deg + 1]], dtype=object)
    Vinv = sp.Matrix(V.tolist()).inv_mod(P)
    Vinv = np.array(Vinv.tolist(), dtype=object)
    stack = np.array([M.astype(object) for M in Ms])          # (deg+1, rows, cols)
    coef = np.tensordot(Vinv, stack, axes=(1, 0)) % P          # coef[k] = coefficient of t^k
    # verify on remaining points
    for t in ts[deg + 1:]:
        val = sum(coef[k] * pow(int(t), k, P) for k in range(deg + 1)) % P
        if not np.array_equal(val.astype(np.int64), mats(t, N)[0]):
            return None
    return [c.astype(np.int64) for c in coef]

# 1. Q_4 affine in t?
N4 = 4
M_a, cols4 = mats(0, N4); M_b, _ = mats(1, N4); M_c, _ = mats(2, N4)
Qa, Qb, Qc = (top_block(M, N4, cols4) for M in (M_a, M_b, M_c))
print('Q_4 affine in g_3:', not np.any((Qc - 2 * Qb + Qa) % P), '| depends on g_3:', bool(np.any((Qb - Qa) % P)), flush=True)
Q0, Q1 = Qa % P, (Qb - Qa) % P
# 2. fixed 45x45 minor of Q(t) = Q0 + t Q1; choose rows/cols at a random t
t0 = r()
Qt = (Q0 + t0 * Q1) % P
rk, pivc, _ = rref_mod_p(Qt.copy())
rk2, pivr, _ = rref_mod_p(Qt[:, pivc].T.copy())
print('generic rank Q_4:', rk, flush=True)
sub = lambda t: ((Q0 + t * Q1) % P)[np.ix_(pivr, pivc)]
def det_mod(A):
    A = A.copy() % P; n = len(A); d = 1
    for c in range(n):
        nz = np.nonzero(A[c:, c])[0]
        if len(nz) == 0: return 0
        k = c + nz[0]
        if k != c: A[[c, k]] = A[[k, c]]; d = -d
        d = d * int(A[c, c]) % P
        iv = inv_mod(int(A[c, c]))
        A[c + 1:] = (A[c + 1:] - (A[c + 1:, c:c + 1] * iv % P) * A[c][None, :]) % P
    return d % P
D = rk + 1
xs = list(range(1, D + 2)); ys = [det_mod(sub(x)) for x in xs]
tt = sp.Symbol('t')
Vm = sp.Matrix([[pow(x, k, P) for k in range(len(xs))] for x in xs]).inv_mod(P)
cf = [int(c) % P for c in (Vm * sp.Matrix(ys))]
poly = sp.Poly(list(reversed(cf)), tt, modulus=P)
fac = sp.factor_list(poly.as_expr(), tt, modulus=P)
lin_roots = []
for f, e in fac[1]:
    fp = sp.Poly(f, tt, modulus=P)
    if fp.degree() == 1:
        a1, a0 = [int(c) % P for c in fp.all_coeffs()]
        lin_roots.append((-a0 * inv_mod(a1)) % P)
print('minor degree', poly.degree(), '; factor degrees', sorted(sp.Poly(f, tt).degree() for f, e in fac[1]), flush=True)
tstar = None
for z in lin_roots:
    rkz, _, _ = rref_mod_p(((Q0 + z * Q1) % P).copy())
    print(f'  root t={z}: rank Q_4 = {rkz}')
    if rkz == rk - 1:
        tstar = z
if tstar is None:
    print('no accident root found'); sys.exit()
# 3. M_6 at t*: interpolate in s = t - t*
N6 = 6
for deg in (4, 8, 12):
    ts = [(tstar + k) % P for k in range(deg + 3)]
    coef = interp_matrix(N6, ts, deg)
    if coef is not None:
        break
print('M_6 entries polynomial in g_3 of degree <=', deg, flush=True)
M0 = sum(coef[k] * pow(int(tstar), k, P) for k in range(deg + 1)) % P
M1 = sum(coef[k] * (k * pow(int(tstar), k - 1, P) if k else 0) for k in range(deg + 1)) % P
r0, _, _ = rref_mod_p(M0.copy())
nr, nc = M0.shape
T = np.zeros((2 * nr, 2 * nc), dtype=np.int64)
T[:nr, :nc] = M0; T[nr:, :nc] = M1; T[nr:, nc:] = M0
rT, _, _ = rref_mod_p(T.copy())
print(f'M_6 at accident: rank {r0} (kernel {nc - r0}); dim ker [[M0,0],[M1,M0]] = {2 * nc - rT} '
      f'(m = 1 iff = {nc - r0} + {nc - r0 - 1})')
