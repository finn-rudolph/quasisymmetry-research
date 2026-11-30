"""M123: M119's ten stage-10 residual numerators on any polynomial family of the weighted parameter space.

The numerators are the slice eps = 1 of quasi-homogeneous P^_i(w; h, g, s, eps) (weights nu = (5,4,3,3,2) on
w = (A, B, C, Y, Z), 1 on h, g, s, 2 on eps; lane/grading.py). A family substitutes polynomials in parameter
variables for h, g, s, eps. Examples (parameters a, b, c):
  ray / eps-line of direction Q:  h,g,s = Q,  eps = a           (P^(w; Q, eps) ~ the numerators at Q / sqrt(eps))
  the line (1, a, 1):            h,g,s = 1, a, 1,  eps = 1
  the plane (1, a, b):           h,g,s = 1, a, b,  eps = 1
  the chart h = 1 of everything: h,g,s = 1, a, b,  eps = c       (covers all h != 0: (h, g, s) ~ (1, g/h, s/h, 1/h^2))

usage as a library: build(residuals, params, h, g, s, eps) -> (ctx, [10 fmpq_mpoly]) in A, B, C, Y, Z, params
command line:
  swarm/sw run M123 swarm/M123/lane/param_system.py RESIDUALS PARAMS H G S EPS OUT.ms PRIME [--guards G1,G2,..]
    PARAMS 'a,b'; H, G, S, EPS polynomial strings in the parameters; guards (assumed nonzero; Rabinowitsch rows
    via qslib.msolve.write_input) polynomial strings in the parameters. PRIME 0 writes characteristic 0.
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


def parse_poly(ctx, text):
    """an exact polynomial from a string ('3+5*a', 'a^2-1/2*b'): integer literals become fmpq, '^' is a power."""
    env = {n: g for n, g in zip(ctx.names(), ctx.gens())}
    env['Q_'] = flint.fmpq
    expr = re.sub(r'(?<![A-Za-z_0-9])(\d+)', r'Q_(\1)', text.replace('^', '**'))
    expr = re.sub(r'\*\*Q_\((\d+)\)', r'**\1', expr)
    val = eval(expr, {'__builtins__': {}}, env)
    return val if isinstance(val, flint.fmpq_mpoly) else ctx.constant(val)


def build(residuals, params, h, g, s, eps):
    names = ('A', 'B', 'C', 'Y', 'Z') + tuple(params)
    ctx = flint.fmpq_mpoly_ctx.get(names, 'degrevlex')
    subs = [parse_poly(ctx, x) for x in (h, g, s, eps)]
    cache = {}

    def power(k, e):
        if (k, e) not in cache:
            cache[(k, e)] = subs[k] ** e
        return cache[(k, e)]

    out = []
    for line in open(residuals).read().splitlines():
        terms = parse(line.split(':', 1)[1].strip())
        wts = [sum(x * y for x, y in zip(NU, e[:5])) + sum(e[5:]) for _, e in terms]
        rho = max(wts)
        groups = {}
        for (c, e), wt in zip(terms, wts):
            groups.setdefault((e[5], e[6], e[7], (rho - wt) // 2), []).append((c, e[:5]))
        acc = ctx.from_dict({})
        zeros = (0,) * len(params)
        for (a, b, c3, k), lst in groups.items():
            wpoly = ctx.from_dict({tuple(w) + zeros: flint.fmpq(c.numerator, c.denominator) for c, w in lst})
            acc += wpoly * power(0, a) * power(1, b) * power(2, c3) * power(3, k)
        out.append(acc)
    return ctx, out


def main():
    args = sys.argv[1:]
    guards = []
    if '--guards' in args:
        k = args.index('--guards'); guards = args[k + 1].split(','); del args[k:k + 2]
    res, params, h, g, s, eps, outpath, prime = args
    params = params.split(',')
    ctx, ps = build(res, params, h, g, s, eps)
    for i, f in enumerate(ps):
        print(f'P^_{i}: {len(f)} terms, total degree {f.total_degree()}')
    from qslib import msolve
    gpolys = [parse_poly(ctx, x) for x in guards]
    info = msolve.write_input(outpath, ps, int(prime), guards=gpolys or None)
    print(f'wrote {outpath}: variables {info.variables}, {info.n_polys} polynomials, guards {guards}, '
          f'sha256 {info.sha256[:16]}')


if __name__ == '__main__':
    main()
