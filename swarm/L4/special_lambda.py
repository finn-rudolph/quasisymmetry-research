"""All toroidal 'mode numbers' lam (complex, any value) for which the per-mode linearised system of mode2d.py has a
non-zero formal solution at the base point: gcd over GF(p) of two random combinations of maximal minors of the
truncated system A(lam) (a polynomial matrix in lam), computed by evaluation + interpolation.
usage: special_lambda.py M a c1 c2 c3 c4 R0 z0"""
import sys, random, numpy as np, sympy as sp
from fractions import Fraction
from modp import P, inv, sqrt_m1
from mode2d import setup, system


def det_modp(A):
    A = A.copy() % P; n = A.shape[0]; d = 1
    for c in range(n):
        nz = np.nonzero(A[c:, c])[0]
        if len(nz) == 0:
            return 0
        k = c + nz[0]
        if k != c:
            A[[c, k]] = A[[k, c]]; d = -d
        d = d * int(A[c, c]) % P
        iv = inv(A[c, c])
        rows = np.arange(c + 1, n)
        fac = A[rows, c] * iv % P
        A[c + 1:] = (A[c + 1:] - (fac[:, None] * A[c][None, :]) % P) % P
    return d % P


def interp(xs, ys):
    """coefficients (low->high) of the polynomial through (xs, ys) mod P, via sympy over GF(P)."""
    x = sp.Symbol('x')
    poly = sp.Poly(0, x, modulus=P)
    # Newton divided differences mod P
    n = len(xs); coef = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * inv((xs[i] - xs[i - j]) % P) % P
    res = sp.Poly(coef[-1], x, modulus=P)
    for i in range(n - 2, -1, -1):
        res = res * sp.Poly(x - xs[i], x, modulus=P) + sp.Poly(coef[i], x, modulus=P)
    return res


if __name__ == "__main__":
    M = int(sys.argv[1]); a = Fraction(sys.argv[2]); cs = [Fraction(c) for c in sys.argv[3:7]]
    R0, z0 = Fraction(sys.argv[7]), Fraction(sys.argv[8])
    ops, info = setup(M, a, cs, R0, z0)
    n = ops['S'].n
    rng = np.random.default_rng(11)
    A0, _ = system(ops, 5)
    Rm = [rng.integers(0, P, size=(n, A0.shape[0])) for _ in range(2)]
    deg = 3 * n + 2
    xs = list(range(1000, 1000 + deg + 1))
    polys = []
    for R in Rm:
        ys = []
        for lam in xs:
            A, _ = system(ops, lam)
            # exact R @ A mod P in chunks of 2048 inner terms (entries < 2^26)
            RA = np.zeros((n, n), dtype=np.int64)
            for k in range(0, A.shape[0], 2048):
                RA = (RA + (R[:, k:k + 2048] @ A[k:k + 2048]) % P) % P
            ys.append(det_modp(RA))
        polys.append(interp(xs, ys))
    g = sp.gcd(polys[0], polys[1])
    I = sqrt_m1()
    print(f"M={M} a={a} c={[str(c) for c in cs]} base=({R0},{z0}); minor degrees {polys[0].degree()}, {polys[1].degree()};"
          f" gcd degree {g.degree()}")
    fl = sp.factor_list(g)
    x = sp.Symbol('x')
    for fac, mult in fl[1]:
        roots = ""
        if fac.degree() == 1:
            r = (-fac.all_coeffs()[1] * inv(fac.all_coeffs()[0])) % P
            names = {0: '0', I: 'i', P - I: '-i', 2 * I % P: '2i', P - 2 * I % P: '-2i'}
            roots = f" root {r} ({names.get(r, '?')})"
        print(f"  factor degree {fac.degree()} multiplicity {mult}{roots}")
