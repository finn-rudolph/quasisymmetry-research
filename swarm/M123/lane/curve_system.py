"""M123: M119's ten stage-10 residual numerators along a curve of the weighted parameter space, as polynomials in
(A, B, C, Y, Z, t) over Q (python-flint fmpq_mpoly).

The numerators are the slice eps = 1 of quasi-homogeneous P^_i(w; h, g, s, eps) (lane/grading.py). The curve:
(h, g, s) = P + t Q, eps = e0 + e1 t + e2 t^2.  Examples:
  the eps-line through the direction Q:  P = Q, Q = 0, E = (0, 1)   (eps = t; the ray t' Q with t'^2 = 1/eps)
  the brief's lines:                      E = (1,)
usage as a library: polys(residuals_path, P, Q, E) -> (ctx, [10 fmpq_mpoly]);
command line: swarm/sw run M123 swarm/M123/lane/curve_system.py RESIDUALS P Q E OUT.ms PRIME [--divide-t]
  writes an msolve input (qslib.msolve.write_input) in A, B, C, Y, Z, t and prints its summary.
"""
import sys
import re
from fractions import Fraction
import flint

NU = (5, 4, 3, 3, 2)
NAMES = ('A', 'B', 'C', 'Y', 'Z', 'h', 'g', 's')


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


def polys(residuals, P, Q, E, divide_t=False):
    ctx = flint.fmpq_mpoly_ctx.get(('A', 'B', 'C', 'Y', 'Z', 't'), 'degrevlex')
    A, B, C, Y, Z, t = ctx.gens()
    lin = [flint.fmpq(Fraction(a).numerator, Fraction(a).denominator) + flint.fmpq(Fraction(b).numerator, Fraction(b).denominator) * t
           for a, b in zip(P, Q)]
    eps = sum((flint.fmpq(Fraction(c).numerator, Fraction(c).denominator) * t ** k for k, c in enumerate(E)), ctx.from_dict({}))
    pw = {}

    def power(k, e):
        if (k, e) not in pw:
            base = lin[k] if k < 3 else eps
            pw[(k, e)] = base ** e
        return pw[(k, e)]

    out = []
    for line in open(residuals).read().splitlines():
        terms = parse(line.split(':', 1)[1].strip())
        wts = [sum(x * y for x, y in zip(NU, e[:5])) + sum(e[5:]) for _, e in terms]
        rho = max(wts)
        groups = {}
        for (c, e), wt in zip(terms, wts):
            k = (rho - wt) // 2
            groups.setdefault((e[5], e[6], e[7], k), []).append((c, e[:5]))
        acc = ctx.from_dict({})
        for (a, b, s, k), lst in groups.items():
            wpoly = ctx.from_dict({tuple(w) + (0,): flint.fmpq(c.numerator, c.denominator) for c, w in lst})
            acc += wpoly * power(0, a) * power(1, b) * power(2, s) * power(3, k)
        if divide_t:
            m = min(ex[5] for ex in acc.monoms())
            if m:
                acc = ctx.from_dict({ex[:5] + (ex[5] - m,): c for ex, c in zip(acc.monoms(), acc.coeffs())})
        out.append(acc)
    return ctx, out


def main():
    args = sys.argv[1:]
    divide_t = '--divide-t' in args
    args = [a for a in args if a != '--divide-t']
    res, P, Q, E, outpath, prime = args
    P = [Fraction(x) for x in P.split(',')]
    Q = [Fraction(x) for x in Q.split(',')]
    E = [Fraction(x) for x in E.split(',')]
    ctx, ps = polys(res, P, Q, E, divide_t)
    for i, f in enumerate(ps):
        print(f'P^_{i}: {len(f)} terms, total degree {f.total_degree()}, t-degree {max(m[5] for m in f.monoms())}')
    from qslib import msolve
    info = msolve.write_input(outpath, ps, int(prime))
    print(f'wrote {outpath}: variables {info.variables}, {info.n_polys} polynomials, sha256 {info.sha256[:16]}')


if __name__ == '__main__':
    main()
