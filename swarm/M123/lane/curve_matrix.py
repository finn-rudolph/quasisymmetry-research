"""M123: M119's degree-18 Macaulay matrix of the ten stage-10 residual numerators along a polynomial curve of the
weighted parameter space (h, g, s, eps), as a polynomial matrix in t mod a prime.

The numerators are the slice eps = 1 of quasi-homogeneous P^_i(w; h, g, s, eps) (weights nu = (5,4,3,3,2) on
w = (A, B, C, Y, Z), 1 on h, g, s, 2 on eps; degree rho_i; lane/grading.py). The curve is
    (h, g, s) = P + t Q,   eps = E(t) = e0 + e1 t + e2 t^2.
E = 1 gives the brief's lines. Scaling: P^_i(lam^nu w; lam p, lam^2 eps) = lam^rho_i P^_i(w; p, eps), so at a point
with eps != 0 the system is that of the chart point p / sqrt(eps) (complex jets; real when eps > 0).

usage: swarm/sw run M123 swarm/M123/lane/curve_matrix.py RESIDUALS OUT P Q E [--prime p] [--divide-t]
  P, Q: 'a,b,c' rationals; E: 'e0,e1,e2' (or 'e0' or 'e0,e1').
  --divide-t: divide every numerator by the largest power of t dividing all its coefficients (allowed when t = 0 is
              excluded: a guard, or eps = 0). The power removed is printed.
Multiplier sets and columns as in the brief's line_matrix.py (generic weighted degrees 7, 6, 9, 8, 10, 9, 8, 11, 10, 12;
1560 rows, 1461 columns; column 0 = the constant monomial). OUT has line_matrix.py's format:
'nrows ncols maxdeg prime' then per row 'nnz  col deg c_0 .. c_deg  ...'. OUT.deg: the graded degrees, line 1
R_r = rho_i + nu.mu per row (i, mu), line 2 nu.gamma per column gamma (entry (r, gamma) has t-degree <= R_r - nu.gamma).
"""
import sys
import re
from fractions import Fraction
from functools import cache

W = (4, 3, 2, 2, 1)
NU = (5, 4, 3, 3, 2)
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


def modp(x, p):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p


def homogenized_terms(numerator_line):
    """[(coefficient, w-exponent (5), (a, b, c), k)] with eps^k: the terms of P^_i."""
    terms = parse(numerator_line)
    wts = [sum(x * y for x, y in zip(NU, e[:5])) + sum(e[5:]) for _, e in terms]
    rho = max(wts)
    out = []
    for (c, e), wt in zip(terms, wts):
        assert (rho - wt) % 2 == 0
        out.append((c, e[:5], e[5:], (rho - wt) // 2))
    return rho, out


def main():
    args = sys.argv[1:]
    p = 2147483647
    divide_t = '--divide-t' in args
    args = [a for a in args if a != '--divide-t']
    if '--prime' in args:
        k = args.index('--prime'); p = int(args[k + 1]); del args[k:k + 2]
    res, out, P, Q, E = args
    P = [modp(x, p) for x in P.split(',')]
    Q = [modp(x, p) for x in Q.split(',')]
    E = [modp(x, p) for x in E.split(',')]
    lin = [[a, b] for a, b in zip(P, Q)] + [E]
    pw = [[[1]] for _ in range(4)]

    def power(k, e):
        while len(pw[k]) <= e:
            pw[k].append(polmul(pw[k][-1], lin[k], p))
        return pw[k][e]

    @cache
    def param_poly(i, j, k, l):
        return tuple(polmul(polmul(polmul(power(0, i), power(1, j), p), power(2, k), p), power(3, l), p))

    rows_poly = []
    for n, line in enumerate(open(res).read().splitlines()):
        rho, terms = homogenized_terms(line.split(':', 1)[1].strip())
        acc = {}
        for c, w, abc, k in terms:
            c = modp(c, p)
            pp = param_poly(*abc, k)
            a = acc.setdefault(w, [0] * 64)
            for d, x in enumerate(pp):
                a[d] = (a[d] + c * x) % p
        poly = {}
        for w, a in acc.items():
            while a and a[-1] == 0:
                a.pop()
            if a:
                poly[w] = a
        sh = min(next(k for k, x in enumerate(a) if x) for a in poly.values())
        if divide_t and sh:
            poly = {w: a[sh:] for w, a in poly.items()}
        wd = max(sum(x * y for x, y in zip(w, W)) for w in poly)
        assert wd == GENERIC_WDEG[n], (n, wd)
        rows_poly.append(poly)
        mdeg = max(len(a) - 1 for a in poly.values())
        print(f'numerator {n}: rho {rho}, {len(poly)} w-monomials, t-degree <= {mdeg}, common t-power {sh}'
              f'{" (divided)" if divide_t and sh else ""}', flush=True)
    basis = monomials(0, DEG)
    index = {m: i for i, m in enumerate(basis)}
    nrows = sum(len(monomials(0, DEG - wd)) for wd in GENERIC_WDEG)
    lines, maxdeg, nnz = [], 0, 0
    for n, poly in enumerate(rows_poly):
        mdeg = max(len(a) - 1 for a in poly.values())
        maxdeg = max(maxdeg, mdeg)
        for m in monomials(0, DEG - GENERIC_WDEG[n]):
            ent = []
            for w, a in poly.items():
                col = index[tuple(x + y for x, y in zip(w, m))]
                ent.append(f'{col} {len(a) - 1} ' + ' '.join(map(str, a)))
            nnz += len(poly)
            lines.append(f'{len(poly)}  ' + '  '.join(ent))
    assert len(lines) == nrows
    rhos = [homogenized_terms(l.split(':', 1)[1].strip())[0] for l in open(res).read().splitlines()]
    rdeg = [rhos[n] + sum(a * b for a, b in zip(NU, m)) for n in range(10) for m in monomials(0, DEG - GENERIC_WDEG[n])]
    cdeg = [sum(a * b for a, b in zip(NU, m)) for m in basis]
    with open(out + '.deg', 'w') as f:
        f.write(' '.join(map(str, rdeg)) + '\n' + ' '.join(map(str, cdeg)) + '\n')
    with open(out, 'w') as f:
        f.write(f'{nrows} {len(basis)} {maxdeg} {p}\n')
        f.write('\n'.join(lines) + '\n')
    print(f'{nrows} rows, {len(basis)} columns, max t-degree {maxdeg}, {nnz} polynomial entries; wrote {out}')


if __name__ == '__main__':
    main()
