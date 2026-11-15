"""Check of Lemma B (exact mod p): at a random normal-form 2-jet, the image of the first-generation transfer
T_L : K_{L-1} -> P_m (m = L-4) is annihilated exactly by the functionals D(d) with D in xi_z*(xi.u0, |xi|^2)_{m-1}.
usage: lemmaB_check.py [Lmax] [seed]"""
import sys
from math import comb, factorial
import numpy as np
from gen21 import *

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
p = P
rng = np.random.default_rng(seed)
S2 = Stage(2, p)
a = int(rng.integers(2, p))
X2 = random_jet(S2, 2, rng, level1=(np.array([0, 0, 1]), np.array([a, 0, 1])))
for L in range(6, Lmax + 1):
    m = L - 4
    S = Stage(L - 1, p)
    R = S.R
    Xb = lift(S2, X2, S)
    lev, rlev = S.collev, S.rowlev
    cols = np.nonzero(lev == L - 1)[0]; rows = np.nonzero(rlev == L - 1)[0]
    K = nullspace(S.jacobian(Xb)[np.ix_(rows, cols)], p)
    chi, u = S.fields(Xb)
    B = grad(R, chi); F = dot(R, B, B); gF = grad(R, F)
    T = np.zeros((comb(m + 2, 2), K.shape[1]), dtype=np.int64)
    for j in range(K.shape[1]):
        v = np.zeros(S.nunk, dtype=np.int64); v[cols] = K[:, j]
        dchi, du = S.fields(v)
        dB = grad(R, dchi)
        dF = R.red(2 * dot(R, B, dB))
        duF = R.red(dot(R, du, gF) + dot(R, u, grad(R, dF)))
        T[:, j] = deg_part(R, lap(R, duF), m)
    rT = rank(T, p)
    # functionals: D(d) f = sum_alpha D_alpha alpha! f_alpha ; ideal elements xi_z*(a xi_x + xi_z)*mono, xi_z*|xi|^2*mono
    mons = hom(m); idx = {e: i for i, e in enumerate(mons)}
    def functional(poly):          # poly: dict exponent -> coeff (degree m)
        row = np.zeros(len(mons), dtype=np.int64)
        for e, c in poly.items():
            row[idx[e]] = c * factorial(e[0]) * factorial(e[1]) * factorial(e[2]) % p
        return row
    rowsD = []
    for e in hom(m - 2):
        rowsD.append(functional({(e[0] + 1, e[1], e[2] + 1): a, (e[0], e[1], e[2] + 2): 1}))
    for e in (hom(m - 3) if m >= 3 else []):
        rowsD.append(functional({(e[0] + 2, e[1], e[2] + 1): 1, (e[0], e[1] + 2, e[2] + 1): 1, (e[0], e[1], e[2] + 3): 1}))
    Dm = np.array(rowsD) % p
    ok = not np.any(Dm @ T % p)
    print('L', L, 'rank T_L', rT, '(L-1 =', L - 1, ') ideal functionals annihilate im T:', ok,
          ' rank of ideal functionals', rank(Dm, p), '= C(m,2)+m-2 =', comb(m, 2) + m - 2,
          ' = dim P_m - rank T:', comb(m + 2, 2) - rT)
