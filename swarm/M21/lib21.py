"""M21 helpers on top of M16's vj.py: series calculus (float or exact mod p), Phi = Delta(u.grad F), strain form.
All series are coefficient vectors over vj.Ring (monomials in x,y,z up to degree N)."""
import os, sys, json
from math import comb
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M16'))
from vj import Ring, Stage, P, rank, nullspace, rref, inv, hom, solve_affine  # noqa


def grad(R, f):
    return [R.d(f, k) for k in range(3)]


def lap(R, f):
    return R.red(sum(R.d(R.d(f, k), k) for k in range(3)))


def dot(R, a, b):
    return R.red(sum(R.mul(a[k], b[k]) for k in range(3)))


def deg_part(R, f, d):
    return np.array([f[R.idx[m]] for m in hom(d)])


def trunc(R, f, d):
    """keep degrees <= d"""
    g = f.copy()
    g[R.deg > d] = 0
    return g


def half(R, a):
    return (a * inv(2, R.p) % R.p) if R.p else a / 2


def phi_series(R, chi, u):
    """Phi = Delta(u . grad |grad chi|^2) as a series (valid through the degree allowed by the truncation)"""
    B = grad(R, chi)
    F = dot(R, B, B)
    uF = dot(R, u, grad(R, F))
    return lap(R, uF), uF, F, B


def strain(R, u):
    """S_ij = (d_i u_j + d_j u_i)/2 as a 3x3 list of series, and A_ij = (d_i u_j - d_j u_i)/2"""
    g = [[R.d(u[j], i) for j in range(3)] for i in range(3)]   # g[i][j] = d_i u_j
    S = [[half(R, R.red(g[i][j] + g[j][i])) for j in range(3)] for i in range(3)]
    A = [[half(R, R.red(g[i][j] - g[j][i])) for j in range(3)] for i in range(3)]
    return S, A


def hess(R, f):
    return [[R.d(R.d(f, i), j) for j in range(3)] for i in range(3)]


def strain_form(R, chi, u):
    """Xi = 2 div(S grad F) + 4 Hess chi : (B.grad) S   (Lemma A: equals Phi on Z_{L-1} through degree L-4)"""
    B = grad(R, chi)
    F = dot(R, B, B)
    gF = grad(R, F)
    S, A = strain(R, u)
    h = hess(R, chi)
    SgF = [R.red(sum(R.mul(S[i][j], gF[j]) for j in range(3))) for i in range(3)]
    div = R.red(sum(R.d(SgF[i], i) for i in range(3)))
    t = R.zero()
    for i in range(3):
        for j in range(3):
            BS = R.red(sum(R.mul(B[k], R.d(S[i][j], k)) for k in range(3)))
            t = R.red(t + R.mul(h[i][j], BS))
    return R.red(2 * div + 4 * t)


def load_x3_center(float_=True):
    d = json.load(open(os.path.join(HERE, '..', 'X3', 'runs', 'certcenter_decimal.json')))
    c = d['coefficients']
    if float_:
        return np.array([float(s) for s in c])
    return c


def load_x12_center(float_=True):
    d = json.load(open(os.path.join(HERE, '..', 'X12', 'runs', 'optimized_certificate_center.json')))
    return d
