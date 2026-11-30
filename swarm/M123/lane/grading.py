"""M123: a hidden grading of M119's ten stage-10 residual numerators.

Claim tested: with weights nu = (5, 4, 3, 3, 2) on w = (A, B, C, Y, Z) (= M119's weights + 1) and weight 1 on h, g, s,
every term of numerator i has weight rho_i - 2k (k >= 0). So the numerators are the slice eps = 1 of polynomials
P^_i(w; h, g, s, eps) = sum_k eps^k P_i^(rho_i - 2k), quasi-homogeneous of degree rho_i for the weights
(nu; 1, 1, 1; 2).

usage: swarm/sw run M123 swarm/M123/lane/grading.py RESIDUALS
Prints, per numerator: rho_i, the multiset of weight defects k, the number of terms, and whether all parities agree.
"""
import sys
import re
from collections import Counter
from fractions import Fraction

NAMES = ('A', 'B', 'C', 'Y', 'Z', 'h', 'g', 's')
NU = (5, 4, 3, 3, 2, 1, 1, 1)
WT = (4, 3, 2, 2, 1, 0, 0, 0)


def parse(num):
    out = []
    for term in re.findall(r'[+-]?[^+-]+', num):
        c = Fraction(-1 if term.startswith('-') else 1)
        e = [0] * 8
        for f in term.lstrip('+-').split('*'):
            if f[0].isdigit():
                c *= Fraction(f)
            else:
                n, *pw = f.split('^')
                e[NAMES.index(n)] += int(pw[0]) if pw else 1
        out.append((c, tuple(e)))
    return out


def main():
    ok = True
    for n, line in enumerate(open(sys.argv[1]).read().splitlines()):
        shifts, num = line.split(':', 1)
        terms = parse(num.strip())
        wts = [sum(a * b for a, b in zip(NU, e)) for _, e in terms]
        rho = max(wts)
        defects = Counter((rho - x) for x in wts)
        parity = all((rho - x) % 2 == 0 for x in wts)
        ok &= parity
        wdeg = max(sum(a * b for a, b in zip(WT, e)) for _, e in terms)
        pdeg = max(sum(e[5:]) for _, e in terms)
        print(f'numerator {n}: shifts {shifts.strip()}, {len(terms)} terms, wdeg {wdeg}, param degree <= {pdeg}, '
              f'rho = {rho}, eps-degree <= {max(defects) // 2}, parities agree: {parity}; '
              f'defects {dict(sorted(defects.items()))}')
    print('ALL PARITIES AGREE' if ok else 'PARITY FAILS')
    return 0 if ok else 3


if __name__ == '__main__':
    sys.exit(main())
