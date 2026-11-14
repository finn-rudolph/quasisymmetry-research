"""Unit test: float build_matrix3 (3-variable backgrounds) against P1's mod-p build_matrix on random small-integer
s-independent jets (entries are integers, compared mod p)."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m9lib import Alg, S3, load_lin, build_matrix3, wrap
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from serp import Ser, P
import rigid_rank as rr
rng = np.random.default_rng(1)
N = 4
nt = N + 3
A = Alg(nt)
lin_fun, keys = load_lin('lin')
lin_p1, keys_p1 = rr.load_lin()
assert list(keys) == list(keys_p1)
# random integer 2-variable (psi, t) series for E, F, b, w, C(psi), P(psi); jets derived consistently
def rnd2(only_psi=False):
    a = np.zeros(A.n)
    for i, m in enumerate(A.monos):
        if m[1] == 0 and (not only_psi or m[2] == 0):
            a[i] = rng.integers(-1, 2)
    a[0] = rng.integers(1, 3)
    return a
base = {'E': rnd2(), 'F': rnd2(), 'b': rnd2(), 'w': rnd2(), 'C': rnd2(True), 'P': rnd2(True)}
from m9lib import _dd
bg = {}
for nm in ('E', 'F'):
    for sfx, axs in (('', ()), ('_p', (0,)), ('_s', (1,)), ('_t', (2,)), ('_pp', (0, 0)), ('_ps', (0, 1)),
                     ('_pt', (0, 2)), ('_ss', (1, 1)), ('_st', (1, 2)), ('_tt', (2, 2))):
        bg[nm + sfx] = _dd(A, base[nm], axs)
for sfx, axs in (('', ()), ('_p', (0,)), ('_t', (2,)), ('_pp', (0, 0)), ('_pt', (0, 2)), ('_tt', (2, 2))):
    bg['b' + sfx] = _dd(A, base['b'], axs)
bg['w'], bg['w_p'] = base['w'], A.d(base['w'], 0)
bg['C'], bg['C_p'], bg['C_pp'] = base['C'], A.d(base['C'], 0), A.d(A.d(base['C'], 0), 0)
bg['P'], bg['P_p'] = base['P'], A.d(base['P'], 0)
coefs = [c.a for c in lin_fun(wrap(A, bg))]
M, cols, dmax = build_matrix3(A, coefs, keys, N)
# P1 version: 2-variable Ser mod p, a[i, k] = coefficient of psi^i t^k
def toSer(a):
    arr = np.zeros((nt + 1, nt + 1), dtype=np.int64)
    for i, m in enumerate(A.monos):
        if m[1] == 0:
            arr[m[0], m[2]] = int(round(a[i])) % P
    return Ser(arr, nt)
bgp = {k: toSer(v) for k, v in bg.items()}
Mp, colsp = rr.build_matrix(bgp, N, lin_p1, keys_p1)
assert [tuple(c) for c in colsp] == [tuple(c) for c in cols]
Mi = np.round(M).astype(np.int64)
print('max |M|', np.abs(M).max(), 'integrality', np.abs(M - np.round(M)).max())
print('mismatches mod p:', int(np.sum((Mi % P) != (Mp % P))), 'of', M.size, 'nonzero', int(np.sum(Mp != 0)))
