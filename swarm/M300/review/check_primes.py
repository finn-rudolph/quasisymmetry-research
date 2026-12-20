"""Referee check (M300 result 2): the arithmetic behind the reduction argument for the vacuum conic.

- q (M277 vacuum_point.txt) irreducible over Q (flint fmpz_poly factorisation, independent of sympy);
- at p = 1000537 and 1000721: the chosen root A of q mod p is simple; h(A, s), g(A, s) have exactly one common root
  over the algebraic closure of F_p (gcd of degree 1) and nonzero leading coefficients in s;
- the denominators of N(A, s) = A(4s-5)/(2(A^2-1)(A^2+1)(s-1)^2(2s-3)) do not vanish; n^2, A^2-1, A+e, -1 are squares;
- whether s lies in Q(A): gcd of h, g over Q(A) (via the resultant structure) is checked by the degree of the gcd mod p
  at several roots.
"""
import sympy as sp
from flint import fmpz_poly, nmod_poly

A, s = sp.symbols('A s')
txt = open('swarm/M277/vacuum_point.txt').read().splitlines()
h = sp.sympify(next(x for x in txt if x.startswith('h(A, s) = ')).split(' = ', 1)[1], locals={'A': A, 's': s})
g = sp.sympify(next(x for x in txt if x.startswith('g(A, s) = ')).split(' = ', 1)[1], locals={'A': A, 's': s})
q = sp.sympify(next(x for x in txt if x.startswith('q(A) = ')).split(' = ', 1)[1], locals={'A': A})

qc = [int(c) for c in reversed(sp.Poly(q, A).all_coeffs())]
fq = fmpz_poly(qc)
fac = fq.factor()
print('q: degree %d, content %s, flint factorisation: %d factor(s), degrees %s'
      % (fq.degree(), fac[0], len(fac[1]), [(f.degree(), m) for f, m in fac[1]]))
# q is even: q(A) = r(A^2)
assert all(qc[i] == 0 for i in range(1, len(qc), 2))
r = fmpz_poly(qc[0::2])
print('q(A) = r(A^2), r of degree %d, r irreducible: %s' % (r.degree(), len(r.factor()[1]) == 1 and r.factor()[1][0][1] == 1))
# resultant of h, g in s, factored
res = sp.factor_list(sp.resultant(sp.Poly(h, s), sp.Poly(g, s)).as_expr())
print('Res_s(h, g) factors: %s' % [(sp.Poly(f, A).degree(), m) for f, m in res[1]])
print('q divides Res_s(h, g): %s' % any(sp.expand(f - q / sp.Poly(q, A).LC() * sp.Poly(f, A).LC()) == 0 for f, _ in res[1]))


def polyp(expr, var, p, sub=None):
    P = sp.Poly(expr, var)
    cs = []
    for c in reversed(P.all_coeffs()):
        if sub is not None:
            c = sp.Poly(c, A)
            c = sum(int(cc) * pow(sub, m[0], p) for m, cc in zip(c.monoms(), c.coeffs()))
        cs.append(int(c) % p)
    return nmod_poly(cs, p)


for p, Av in ((1000537, 755436), (1000721, 909291)):
    qp = polyp(q, A, p)
    rts = qp.roots()
    mult = dict((int(x), m) for x, m in rts)
    dq = qp.derivative()
    print('\np = %d (= %d mod 4): roots of q mod p %s; q(A) = %d, q\'(A) = %d (simple: %s)'
          % (p, p % 4, sorted(mult.items()), int(qp(Av)), int(dq(Av)), int(dq(Av)) != 0))
    hp, gp = polyp(h, s, p, Av), polyp(g, s, p, Av)
    G = hp.gcd(gp)
    print('   deg h(A, .) = %d, deg g(A, .) = %d mod p (true degree in s: %d, %d); gcd degree %d, gcd = %s'
          % (hp.degree(), gp.degree(), sp.Poly(h, s).degree(), sp.Poly(g, s).degree(), G.degree(), G))
    sv = (-int(G.coeffs()[0])) * pow(int(G.coeffs()[1]), -1, p) % p
    dens = [Av, (Av * Av - 1) % p, (Av * Av + 1) % p, (sv - 1) % p, (2 * sv - 3) % p]
    Nv = Av * (4 * sv - 5) * pow(2 * (Av * Av - 1) * (Av * Av + 1) * (sv - 1) ** 2 * (2 * sv - 3), -1, p) % p
    leg = lambda a: pow(a % p, (p - 1) // 2, p)  # noqa: E731
    e2 = (Av * Av - 1) % p
    print('   s = %d; denominators of N nonzero: %s; N = %d; Legendre(N) = %d, Legendre(A^2-1) = %d, Legendre(-1) = %d'
          % (sv, all(d % p for d in dens), Nv, leg(Nv), leg(e2), leg(p - 1)))
    from sympy.ntheory.residue_ntheory import sqrt_mod
    ev = sqrt_mod(e2, p)
    print('   e = %d: Legendre(A+e) = %d, Legendre(A-e) = %d, (A+e)(A-e) = %d' % (ev, leg(Av + ev), leg(Av - ev), (Av + ev) * (Av - ev) % p))
    print('   4s - 5 = %d, s - 1 = %d (om != n), n^2 != 0: %s' % ((4 * sv - 5) % p, (sv - 1) % p, Nv != 0))
