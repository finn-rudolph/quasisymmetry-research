"""
Floating-point cross-check of Proposition 7.6 at its exceptional points (result.md, Section 7e.2); not part of a proof.
At al = ga = 0, be^2 a root of q_n, de = -be[54 be^2/n^2 + (2n^2+5)/4], n = 4, 5, 7, and for two choices of the quintic
part of f, the truncated linear system (Xi) is assembled as in multipole_lin.py and the dimension of the space of
admissible (c0, c1) is computed from numerical ranks (SVD):  1 at truncation degree 4,  0 at degrees 5 and 6.
Run: python3 code/multipole_exc_check.py      (1 s)
"""
import sys, math
import numpy as np
from fractions import Fraction as Fr
import multipole_lin as ml
from rigidity_cert import GQ

def matrices(n, f, D):
    # copy of ml.one_jet_dim returning float matrices
    fx, fz = ml.dx(f), ml.dz(f)
    R = {(0, 0): GQ(1), (1, 0): GQ(1)}
    R2 = ml.polymul(R, R, 2); R3 = ml.polymul(R2, R, 3)
    monos = [(i, d - i) for d in range(D + 1) for i in range(d + 1)]
    idx = {}
    for comp in range(3):
        for mo in monos:
            idx[(comp, mo)] = len(idx)
    eqs = [(e, mo) for e in range(4) for mo in monos if mo[0] + mo[1] <= D - 1]
    eidx = {k: r for r, k in enumerate(eqs)}
    M = np.zeros((len(eqs), len(idx)), dtype=complex)
    inn = GQ(0, n)
    def add(e, poly_coef, comp, deriv):
        for mo in monos:
            i, j = mo
            if deriv == 'x':
                if i < 1: continue
                base = {(i - 1, j): GQ(i)}
            elif deriv == 'z':
                if j < 1: continue
                base = {(i, j - 1): GQ(j)}
            else:
                base = {(i, j): GQ(1)}
            pr = ml.polymul(poly_coef, base, D - 1)
            col = idx[(comp, mo)]
            for mm, v in pr.items():
                M[eidx[(e, mm)], col] += complex(float(v.a), float(v.b))
    Dm = D - 1
    sc = lambda c, p: {k: c * v for k, v in p.items()}
    A_, P_, Z_ = 0, 1, 2
    add(0, ml.polymul(R3, fx, Dm), P_, 'x'); add(0, ml.polymul(R3, fz, Dm), P_, 'z'); add(0, sc(2 * inn, R), P_, '')
    add(0, {(0, 0): GQ(2)}, A_, ''); add(0, sc(inn, ml.polymul(R, fx, Dm)), A_, ''); add(0, sc(inn, ml.polymul(R, fz, Dm)), Z_, '')
    add(1, sc(GQ(2), ml.polymul(R2, fx, Dm)), A_, 'x'); add(1, ml.polymul(R2, fz, Dm), A_, 'z'); add(1, {(0, 0): inn}, A_, '')
    add(1, R2, P_, 'x'); add(1, ml.polymul(R2, fz, Dm), Z_, 'x')
    add(2, ml.polymul(R2, fx, Dm), Z_, 'x'); add(2, sc(GQ(2), ml.polymul(R2, fz, Dm)), Z_, 'z'); add(2, {(0, 0): inn}, Z_, '')
    add(2, R2, P_, 'z'); add(2, ml.polymul(R2, fx, Dm), A_, 'z')
    add(3, {(0, 0): GQ(1)}, A_, ''); add(3, R, A_, 'x'); add(3, sc(inn, R), P_, ''); add(3, R, Z_, 'z')
    keep = [idx[(P_, (0, 0))], idx[(P_, (0, 1))]]
    rest = [c for c in range(len(idx)) if c not in keep]
    return M, keep, rest

def jetdim(n, f, D, tol=1e-9):
    M, keep, rest = matrices(n, f, D)
    # scale columns
    def nrank(A):
        s = np.linalg.svd(A, compute_uv=False)
        return int((s > tol * s[0]).sum()), s
    r_all, s_all = nrank(M)
    r_rest, s_rest = nrank(M[:, rest])
    return 2 - (r_all - r_rest), s_all

for nv in (4, 5, 7):
    Aq = 62208 / nv ** 2; Bq = -288 * (nv ** 2 - 4); Cq = 2 * nv ** 4
    for sgn in (-1, 1):
        t = (-Bq + sgn * math.sqrt(Bq * Bq - 4 * Aq * Cq)) / (2 * Aq)
        b = math.sqrt(t); d = -b * (54 * b * b / nv ** 2 + (2 * nv * nv + 5) / 4)
        for e5 in ((0, 0), (0.7, -0.3)):
            f = ml.harmonic_f(Fr(0), Fr(b), {4: (Fr(0), Fr(d)), 5: (Fr(e5[1]), Fr(e5[0]))}, 9)
            out = [jetdim(nv, f, D)[0] for D in (4, 5, 6)]
            print("n=%d beta=%.5f quintic=%s: dim of (c0,c1) at D=4,5,6: %s" % (nv, b, e5, out))
