"""M123 referee: checks of the lane's grading statements (result.md Section 5, NOTES items 1, 7, 16), from the residual
file with the referee's parser (refcheck.py).

1. rank of the lattice spanned by the differences of the exponent vectors of terms within each numerator, in
   (A,B,C,Y,Z,h,g,s) (8 variables) and after homogenising with eps (9 variables);
2. in M119's weights (4,3,2,2,1) on the jets and 1 on eps (h, g, s weight 0), the largest degree of each numerator
   after homogenising, against M119's generic degrees (7,6,9,8,10,9,8,11,10,12);
3. the largest monomial h^a g^b s^c dividing each numerator.
usage: grading_check.py RESIDUALS
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcheck import read_residuals, grading, JW            # noqa: E402


def rank(vectors):
    basis = []                                  # rows in echelon form, Fractions
    piv = []
    for v in vectors:
        v = [Fraction(x) for x in v]
        for b, p in zip(basis, piv):
            if v[p]:
                f = v[p] / b[p]
                v = [x - f * y for x, y in zip(v, b)]
        nz = [i for i, x in enumerate(v) if x]
        if nz:
            basis.append(v)
            piv.append(nz[0])
    return len(basis)


def main():
    _, res = read_residuals(sys.argv[1])
    rhos, _ = grading(res)
    d8, d9 = [], []
    for (_, terms), rho in zip(res, rhos):
        e0 = terms[0][1]
        k0 = (rho - (sum(a * b for a, b in zip(JW, e0[:5])) + sum(e0[5:]))) // 2
        for _, e in terms[1:]:
            k = (rho - (sum(a * b for a, b in zip(JW, e[:5])) + sum(e[5:]))) // 2
            d8.append([x - y for x, y in zip(e, e0)])
            d9.append([x - y for x, y in zip(e, e0)] + [k - k0])
    # rank: incremental, stop early when full
    def fast_rank(vs, n):
        seen = set()
        uniq = []
        for v in vs:
            t = tuple(v)
            if t not in seen:
                seen.add(t)
                uniq.append(v)
        r = 0
        basis = []
        for v in uniq:
            if rank(basis + [v]) > len(basis):
                basis.append(v)
                if len(basis) == n:
                    break
        return len(basis)
    print(f'difference lattice rank: {fast_rank(d8, 8)} of 8 without eps; {fast_rank(d9, 9)} of 9 with eps '
          f'(a grading of the homogenised system is a weight vector orthogonal to all differences)')
    w119 = (4, 3, 2, 2, 1)
    degs = []
    for (_, terms), rho in zip(res, rhos):
        best = 0
        for _, e in terms:
            k = (rho - (sum(a * b for a, b in zip(JW, e[:5])) + sum(e[5:]))) // 2
            best = max(best, sum(a * b for a, b in zip(w119, e[:5])) + k)
        degs.append(best)
    print(f'max (M119 weight + eps power) per numerator: {degs} (M119 generic degrees [7, 6, 9, 8, 10, 9, 8, 11, 10, 12])')
    mins = []
    for _, terms in res:
        mins.append(tuple(min(e[i] for _, e in terms) for i in (5, 6, 7)))
    print(f'largest monomial h^a g^b s^c dividing each numerator: {mins}')
    print(f'file shifts (sh, sg, ss): {[s for s, _ in res]}')


if __name__ == '__main__':
    main()
