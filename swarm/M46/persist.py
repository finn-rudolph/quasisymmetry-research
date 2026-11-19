"""M46: PERSISTENCE (exact, all p): the families of families.py are common zeros of all 19 symbolic B-tops, for
all (h0, g0, s0) (identically in the curve parameter t).  Engine: python-flint (fmpq_mpoly), substitution of
N_i/D_i with a common denominator.  Also checks C1 (chart ni2) and the incidences z5, O*, z6.
Second engine: persist_sing.py (Singular, from the cluster SUMMARY file, text written by other code)."""
import time
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from m46lib import load_core, layers
from families import families, h0, g0, s0, t

ctx = fmpq_mpoly_ctx.get(('h0', 'g0', 's0', 't'), Ordering.lex)
GH, GG, GS, GT = ctx.gens()


def sp2fl(e):
    """sympy polynomial in (h0, g0, s0, t) with rational coefficients -> fmpq_mpoly"""
    P = sp.Poly(sp.expand(e), h0, g0, s0, t)
    d = {}
    for mon, c in P.terms():
        c = sp.Rational(c)
        d[tuple(int(m) for m in mon)] = fmpq(int(c.p), int(c.q))
    return ctx.from_dict(d)


def numden(e):
    n, d = sp.fraction(sp.together(sp.sympify(e)))
    return sp2fl(n), sp2fl(d)


def cp2fl(cp):
    return ctx.from_dict({(a, b, c, 0): fmpq(v) for (a, b, c), v in cp.items()})


def pw(f, k, cache):
    key = (id(f), k)
    if key not in cache:
        cache[key] = f ** k if k else ctx.from_dict({(0, 0, 0, 0): fmpq(1)})
    return cache[key]


def subs_top(top, coords, which):
    """top: {e5: cp} (B-top); coords: 4 (num, den) pairs for the exponents listed in `which` (indices into e5; the
    remaining coordinate is set to 1) -> numerator of the substituted B-top (zero iff the B-top vanishes)"""
    E = [max(e[i] for e in top) for i in which]
    cache = {}
    tot = ctx.from_dict({})
    for e, cp in top.items():
        term = cp2fl(cp)
        for (n, d), i, Ei in zip(coords, which, E):
            term = term * pw(n, e[i], cache) * pw(d, Ei - e[i], cache)
        tot = tot + term
    return tot


def main():
    t0 = time.time()
    F = load_core()
    tops = [layers(q)[1][0] for q in F]
    fam = families()
    ok_all = True
    for name in ('C5', 'C6', 'C2', 'C3', 'C4', 'z5', 'Ostar'):
        coords = [numden(e) for e in fam[name]]
        res = [subs_top(top, coords, (0, 1, 3, 4)).is_zero() for top in tops]      # chart nr2 = 1
        print('%-6s vanishes on all 19 B-tops for all p (and t): %s   %.1fs' % (name, all(res), time.time() - t0), flush=True)
        ok_all &= all(res)
    # C1 in the chart ni2 = 1: (Y1, Y2, Y3, Y4) = (-1, t, 0, 0)
    one = ctx.from_dict({(0, 0, 0, 0): fmpq(1)})
    zero = ctx.from_dict({})
    c1 = [(-one, one), (GT, one), (zero, one), (zero, one)]
    res = [subs_top(top, c1, (0, 1, 2, 3)).is_zero() for top in tops]
    print('C1     vanishes on all 19 B-tops for all p (and t): %s' % all(res))
    ok_all &= all(res)
    # negative control: a wrong family must fail
    bad = [numden(e) for e in fam['C6']]
    bad[1] = (bad[1][0] + bad[1][1], bad[1][1])
    res = [subs_top(top, bad, (0, 1, 3, 4)).is_zero() for top in tops]
    print('negative control (C6 with S2 + 1): vanishing rows', sum(res), 'of 19 (must be < 19)')
    print('ALL FAMILIES PERSIST:', ok_all, '%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
