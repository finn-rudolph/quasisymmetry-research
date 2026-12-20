"""M278. P5 rows on the lambda = 4/3 conic with free shear and the index-three cubic pair: pivots, then the
remaining constraints in (A, v, y = W^2), I2 = W (v + A/3). Exact. Prints the constraints and solves them."""
import sys
sys.path.insert(0, "swarm/M278/review/rerun")
import sympy as s
from flint import fmpq
import conic_shear as CS
import conic_solve as CSV

A, v, W, y = s.symbols('A v W y')
LAM = s.Rational(4, 3)


def main():
    f = CS.build(fmpq(4, 3), [3])
    f.pivot(('Q2', -2, 0), 'j2')
    print('j2 =', s.factor(CSV.expr(f, f.sub['j2'], LAM)))
    for key, name in [(('C43', 4, 0), 'a3C'), (('C42', 4, 0), 'b3C'), (('C43', 0, 0), 'e13'),
                      (('C42', 1, 1), 'e31'), (('C43', 1, 1), 'e04'), (('C42', 0, 0), 'pp2'),
                      (('C42', 2, 0), 'e22'), (('Q4', 2, 0), 'e40')]:
        f.pivot(key, name)
    print('a3C =', f.sub['a3C'], ' b3C =', f.sub['b3C'])
    polys = {}
    for key, val in f.eqs.items():
        e = s.factor(CSV.expr(f, val, LAM))
        num = s.together(e).as_numer_denom()[0]
        P = s.Poly(s.expand(num), A, v, W, domain=s.QQ)
        ex = P.as_expr()
        while ex != 0 and s.Poly(ex, W).eval(0) == 0:
            ex = s.cancel(ex/W)
        assert all(m[0] % 2 == 0 for m in s.Poly(ex, W).monoms()), key
        P = s.Poly(ex.subs(W, s.sqrt(y)), A, v, y, domain=s.QQ).primitive()[1]
        polys[key] = P
        print('EQ', key, 'degrees (A, v, y)', P.degree(A), P.degree(v), P.degree(y), 'terms', len(P.terms()), flush=True)
    # distinct generators up to multiples
    gens = []
    for key, P in sorted(polys.items(), key=lambda kv: len(kv[1].terms())):
        if any(P.rem(g).is_zero for g in gens):
            continue
        gens.append(P)
        print('GEN', key, s.factor(P.as_expr()) if len(P.terms()) < 60 else str(P.as_expr())[:300], flush=True)
    print('number of generators not multiples of an earlier one:', len(gens))
    G = s.groebner([g.as_expr() for g in gens], y, v, A, order='lex', domain=s.QQ)
    print('Groebner basis (lex y > v > A):', len(G.exprs))
    for g in G.exprs:
        print('   ', s.factor(g) if len(s.Add.make_args(g)) < 80 else str(g)[:400])
    return f, gens, G


if __name__ == '__main__':
    main()
