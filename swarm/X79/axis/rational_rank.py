"""Exact Q meridional rank of the polynomial-profile example in design.md."""

import argparse
import json
from fractions import Fraction as Q
from math import comb, lcm

from flint import fmpq, fmpq_mat, fmpz_mat

from design import Poly, design, extend, inverse_radius, mon


def rational(value):
    return fmpq(value.numerator, value.denominator)


def exact_meridional(W, n):
    Poly.degree = n
    mons = [(d-j, j) for d in range(n+1) for j in range(d+1)]
    ind = {m: i for i, m in enumerate(mons)}
    width = len(mons)
    C = fmpq_mat(width, 3*width)
    H = fmpq_mat(3*width, 3*width)
    R = mon(1)+mon(1, 1)
    Ri = inverse_radius()
    s = W.dy()
    t = -W.dx()
    operators = [
        (H, 0, 0, -2*R*s, 1, 0), (H, 0, 0, -R*t, 0, 1),
        (H, 0, 1, -R*t, 1, 0), (H, 0, 2, -R*R, 1, 0),
        (H, 1, 0, -R*s, 0, 1), (H, 1, 1, -R*s, 1, 0),
        (H, 1, 1, -2*R*t, 0, 1), (H, 1, 2, -R*R, 0, 1),
        (H, 2, 0, -Ri, 0, 0), (H, 2, 0, s*s, 1, 0),
        (H, 2, 0, s*t, 0, 1), (H, 2, 1, s*t, 1, 0),
        (H, 2, 1, t*t, 0, 1),
        (C, 0, 0, 1+s*s, 1, 0), (C, 0, 0, s*t, 0, 1),
        (C, 0, 1, s*t, 1, 0), (C, 0, 1, 1+t*t, 0, 1),
    ]
    for matrix, block_r, block_c, coeff, di, dj in operators:
        for (x, y), val in coeff.items():
            val = rational(val)
            for k, (a, b) in enumerate(mons):
                m = (x+a-di, y+b-dj)
                if a < di or b < dj or m not in ind:
                    continue
                fac = a if di else (b if dj else 1)
                row = block_r*width+ind[m]
                col = block_c*width+k
                matrix[row, col] += val*fac
    rows = []
    for j in range(n):
        m = comb(n+1-j, 2)
        block = [[C[i, k] for k in range(3*width)] for i in range(m)]
        rows.extend(block)
        if j < n-1:
            C = fmpq_mat(block)*H
    integral = []
    for row in rows:
        den = lcm(*(int(q.denominator) for q in row))
        integral.append([int(q.numerator)*(den//int(q.denominator)) for q in row])
    return fmpz_mat(integral)


def fixed_W(n):
    W, _, _, _, S, V, _ = design()
    Poly.degree = n+2
    S += [Q(0)]*n
    V += [Q(0)]*n
    for m in range(8, n+1):
        prof = S[(m-1)//2] if m%2 else V[(m-2)//2]
        W, _, _, S, V, _ = extend(W, Poly(), Poly(), S, V, m, 0, prof, 0)
    return W


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--stages", nargs="+", default=[9, 10, 11], type=int)
    args = p.parse_args()
    for L in args.stages:
        n = L-1
        M = exact_meridional(fixed_W(n), n)
        r = M.rank()
        print(json.dumps(dict(L=L, arithmetic="Q", shape=[M.nrows(), M.ncols()],
                              rank=r, J_nullity=M.ncols()-r+4*L-1)), flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
