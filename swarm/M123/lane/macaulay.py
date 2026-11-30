"""M123: Macaulay matrices of a polynomial system in all its variables (jets w AND the family parameters), mod p.

Rows: m * f_i for monomials m of degree <= D - deg f_i; columns: monomials of degree <= D; degree = sum of
weights * exponents (default weights 1). e_0 = the constant monomial. Test: is e_0 in the row span mod p?
That is: is there a polynomial identity  sum_i c_i f_i = 1  with deg(c_i f_i) <= D?

Library: build(polys, weights, D) -> (rows as dicts {col: coeff}, column list, row labels)
Command line (system from lane/curve_system.py):
  swarm/sw run M123 swarm/M123/lane/macaulay.py RESIDUALS P Q E D [--prime p] [--weights w1,..,w6] [--divide-t]
      [--guard POLY]   adds u * POLY - 1 (a variable u of weight 1; POLY a string in A..Z, t)
      [--out FILE]     write the matrix (curve_matrix.py format, constant entries) for graded_capped instead of ranks
"""
import sys
import itertools
from fractions import Fraction
import flint


def monomials_upto(nvars, weights, D):
    out = []

    def rec(i, budget, cur):
        if i == nvars:
            out.append(tuple(cur)); return
        for k in range(budget // weights[i] + 1):
            cur.append(k); rec(i + 1, budget - k * weights[i], cur); cur.pop()
    rec(0, D, [])
    return out


def wdeg(m, weights):
    return sum(a * b for a, b in zip(m, weights))


def build(polys, weights, D):
    """polys: list of {exponent tuple: Fraction}. Returns (rows, columns, labels) with rows = list of {col: Fraction}."""
    n = len(weights)
    cols = sorted(monomials_upto(n, weights, D), key=lambda m: (wdeg(m, weights), m))
    index = {m: i for i, m in enumerate(cols)}
    rows, labels = [], []
    for i, f in enumerate(polys):
        df = max(wdeg(m, weights) for m in f)
        for mu in monomials_upto(n, weights, D - df) if D >= df else []:
            rows.append({index[tuple(a + b for a, b in zip(mu, m))]: c for m, c in f.items()})
            labels.append((i, mu))
    return rows, cols, labels


def in_row_span_mod_p(rows, ncols, p, target_col=0):
    """rank of the row matrix and of the matrix with e_target appended, mod p (dense, python-flint)."""
    def red(c):
        return int(c.numerator) * pow(int(c.denominator), -1, p) % p
    M = flint.nmod_mat(len(rows) + 1, ncols, p)
    for r, row in enumerate(rows):
        for c, v in row.items():
            M[r, c] = red(v)
    M[len(rows), target_col] = 1
    r1 = M.rank()
    M2 = flint.nmod_mat(len(rows), ncols, p)
    for r, row in enumerate(rows):
        for c, v in row.items():
            M2[r, c] = red(v)
    r0 = M2.rank()
    return r0, r1


def to_dicts(ps):
    out = []
    for f in ps:
        out.append({tuple(m): Fraction(int(c.p), int(c.q)) for m, c in zip(f.monoms(), f.coeffs())})
    return out


def main():
    sys.path.insert(0, 'swarm/M123/lane')
    from curve_system import polys as curve_polys
    args = sys.argv[1:]
    p = 2147483647
    weights = None
    divide_t = '--divide-t' in args
    args = [a for a in args if a != '--divide-t']
    guard = None
    out = None
    if '--out' in args:
        k = args.index('--out'); out = args[k + 1]; del args[k:k + 2]
    if '--prime' in args:
        k = args.index('--prime'); p = int(args[k + 1]); del args[k:k + 2]
    if '--weights' in args:
        k = args.index('--weights'); weights = tuple(int(x) for x in args[k + 1].split(',')); del args[k:k + 2]
    if '--guard' in args:
        k = args.index('--guard'); guard = args[k + 1]; del args[k:k + 2]
    res, P, Q, E, D = args
    P = [Fraction(x) for x in P.split(',')]; Q = [Fraction(x) for x in Q.split(',')]; E = [Fraction(x) for x in E.split(',')]
    ctx, ps = curve_polys(res, P, Q, E, divide_t)
    polys = to_dicts(ps)
    if guard:
        ctx2 = flint.fmpq_mpoly_ctx.get(('A', 'B', 'C', 'Y', 'Z', 't', 'u'), 'degrevlex')
        polys = [{m + (0,): c for m, c in f.items()} for f in polys]
        g = ctx2.from_str(guard) if hasattr(ctx2, 'from_str') else None
        gd = {tuple(m): Fraction(int(c.p), int(c.q)) for m, c in zip(g.monoms(), g.coeffs())}
        polys.append({**{m[:6] + (m[6] + 1,): c for m, c in gd.items()}, (0,) * 7: Fraction(-1)})
    n = len(next(iter(polys[0])))
    weights = weights or (1,) * n
    rows, cols, labels = build(polys, weights, int(D))
    if out:
        write_constant_matrix(rows, len(cols), p, out)
        print(f'D = {D}, weights {weights}: {len(rows)} rows, {len(cols)} columns; wrote {out}')
        return
    r0, r1 = in_row_span_mod_p(rows, len(cols), p)
    print(f'D = {D}, weights {weights}: {len(rows)} rows, {len(cols)} columns; rank {r0}, with e_0 {r1}: '
          f'{"e_0 IN row span (identity exists mod p)" if r0 == r1 else "e_0 not in row span"}', flush=True)



def write_constant_matrix(rows, ncols, p, path):
    """the Macaulay matrix in curve_matrix.py's format with constant entries (t-degree 0), and a zero .deg file:
    graded_capped MATRIX MATRIX.deg t 0 1 with CAPMAX=0 then asks: is e_0 in the row span (and solves)."""
    def red(c):
        return int(c.numerator) * pow(int(c.denominator), -1, p) % p
    with open(path, 'w') as f:
        f.write(f'{len(rows)} {ncols} 0 {p}\n')
        for row in rows:
            ent = [f'{c} 0 {red(v)}' for c, v in sorted(row.items()) if red(v)]
            f.write(f'{len(ent)}  ' + '  '.join(ent) + '\n')
    with open(path + '.deg', 'w') as f:
        f.write(' '.join(['0'] * len(rows)) + '\n' + ' '.join(['0'] * ncols) + '\n')


if __name__ == '__main__':
    main()
