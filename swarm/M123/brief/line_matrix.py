"""M123 brief writer: M119's degree-18 Macaulay matrix of the ten stage-10 residual numerators on a line
(h, g, s) = P + t Q of parameter space, as a polynomial matrix in t mod a prime.

usage: swarm/sw run M123 swarm/M123/brief/line_matrix.py RESIDUALS OUT P_h,P_g,P_s Q_h,Q_g,Q_s [prime]
  RESIDUALS: full_residuals.txt of swarm/M119/review/gen_full.py (sha256 f75c7748...): lines 'sh sg ss : numerator'
             in A, B, C, Y, Z (= a40, a41, a42, a30, a31; weights 4, 3, 2, 2, 1) and h, g, s.
  The residual is h^sh g^sg s^ss * numerator; off h g s = 0 the monomial is a unit, so the rows use the numerator.
  On a ray (P = 0) every numerator is divided by its power of t (t != 0 is the guard there).
  Multiplier sets: all monomials of weighted degree <= 18 - wdeg_i, wdeg_i the GENERIC weighted degree of numerator i
  (7, 6, 9, 8, 10, 9, 8, 11, 10, 12), as in M119's write_matrix at a generic point. Columns: all 1461 monomials of
  weighted degree <= 18 in M119's order (column 0 = the constant monomial).
OUT (text): 'nrows ncols maxdeg prime' then one line per row: 'nnz  col deg c_0 .. c_deg  col deg ..' (c_k mod prime,
  coefficient of t^k). Also prints the t-degree statistics of the rows.
"""
import sys
from fractions import Fraction
from functools import cache
from pathlib import Path
import re

W = (4, 3, 2, 2, 1)
NAMES = ('A', 'B', 'C', 'Y', 'Z', 'h', 'g', 's')
GENERIC_WDEG = (7, 6, 9, 8, 10, 9, 8, 11, 10, 12)
DEG = 18


@cache
def monomials(index, budget):
    if index == len(W):
        return [()]
    return [(i,) + rest for i in range(budget // W[index] + 1) for rest in monomials(index + 1, budget - i * W[index])]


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


def polmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return r


def main():
    res, out, P, Q, *rest = sys.argv[1:]
    p = int(rest[0]) if rest else 2147483647
    P = [Fraction(x) for x in P.split(',')]
    Q = [Fraction(x) for x in Q.split(',')]
    lin = [[int(a.numerator * pow(a.denominator, -1, p)) % p, int(b.numerator * pow(b.denominator, -1, p)) % p]
           for a, b in zip(P, Q)]
    pw = [[[1]] for _ in range(3)]

    def power(k, e):
        while len(pw[k]) <= e:
            pw[k].append(polmul(pw[k][-1], lin[k], p))
        return pw[k][e]

    @cache
    def param_poly(i, j, k):
        return tuple(polmul(polmul(power(0, i), power(1, j), p), power(2, k), p))

    rows_poly = []
    for n, line in enumerate(Path(res).read_text().splitlines()):
        num = line.split(':', 1)[1].strip()
        acc = {}
        for c, e in parse(num):
            c = c.numerator * pow(c.denominator, -1, p) % p
            w = e[:5]
            pp = param_poly(*e[5:])
            a = acc.setdefault(w, [0] * 40)
            for d, x in enumerate(pp):
                a[d] = (a[d] + c * x) % p
        poly = {}
        for w, a in acc.items():
            while a and a[-1] == 0:
                a.pop()
            if a:
                poly[w] = a
        if all(x == 0 for x in P):   # a ray through the origin: t = 0 is the guard h g s = 0; divide by t^min
            sh = min(next(k for k, x in enumerate(a) if x) for a in poly.values())
            poly = {w: a[sh:] for w, a in poly.items()}
        wd = max(sum(x * y for x, y in zip(w, W)) for w in poly)
        assert wd == GENERIC_WDEG[n], (n, wd)
        rows_poly.append(poly)
    basis = monomials(0, DEG)
    index = {m: i for i, m in enumerate(basis)}
    nrows = sum(len(monomials(0, DEG - wd)) for wd in GENERIC_WDEG)
    lines = []
    degs = []
    maxdeg = 0
    for n, poly in enumerate(rows_poly):
        mdeg = max(len(a) - 1 for a in poly.values())
        mindeg = min(next(k for k, x in enumerate(a) if x) for a in poly.values())
        print(f'numerator {n}: {len(poly)} w-monomials, t-degree {mindeg}..{mdeg}')
        for m in monomials(0, DEG - GENERIC_WDEG[n]):
            ent = []
            for w, a in poly.items():
                col = index[tuple(x + y for x, y in zip(w, m))]
                ent.append(f'{col} {len(a) - 1} ' + ' '.join(map(str, a)))
            lines.append(f'{len(poly)}  ' + '  '.join(ent))
            degs.append(mdeg)
            maxdeg = max(maxdeg, mdeg)
    assert len(lines) == nrows
    with open(out, 'w') as f:
        f.write(f'{nrows} {len(basis)} {maxdeg} {p}\n')
        f.write('\n'.join(lines) + '\n')
    print(f'{nrows} rows, {len(basis)} columns, max t-degree {maxdeg}, sum of row degrees {sum(degs)}; wrote {out}')


if __name__ == '__main__':
    main()
