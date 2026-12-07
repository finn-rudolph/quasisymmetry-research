"""Referee: the eliminations of the first test (w = 1, h_F = 0, varying X), redone on the referee's own reduced
system (wall_reduce_own.py) with flint resultants.  Guards: b (b-1) (b-4) != 0 (b = B is a unit; b = 1, 4 separate).
Usage: wall_elim_own.py F | G | const
"""
import sys, pickle, time
import sympy as sp
import flint
t0 = time.time()
R = pickle.load(open('scratch/M154review/wall_reduced_h0.pkl', 'rb'))
b, l, p = sp.symbols('b l p')
U, V, N, J = (sp.sympify(R[k]) for k in ('U', 'V', 'N', 'J'))
field = {b: b*(2*p - l), l: U + l, p: V + p}
def E(g): return sp.cancel(sum(sp.diff(g, z)*w for z, w in field.items()))
def num(g): return sp.fraction(sp.cancel(g))[0]
ctx = flint.fmpz_mpoly_ctx.get(('b', 'l', 'p'), 'lex')
def fl(e):
    P = sp.Poly(sp.expand(e), b, l, p)
    return ctx.from_dict({m: int(c) for m, c in P.terms()})
guard = sp.Poly(b*(b-1)*(b-4), b)
def strip(r):
    """remove guard factors b, b-1, b-4 from a univariate (in b) flint polynomial; return sympy Poly and removed."""
    rs = sp.Poly(sp.sympify(str(r).replace('^', '**')), b)
    rem = {}
    for g in (b, b-1, b-4):
        k = 0
        while rs.degree() > 0 and sp.rem(rs, sp.Poly(g, b)).is_zero:
            rs = sp.quo(rs, sp.Poly(g, b)); k += 1
        rem[str(g)] = k
    return rs, rem
Nn = sp.factor_list(num(N))[1]
Ff = [q for q, e in Nn if sp.Poly(q, b, l, p).total_degree() == 2][0]
G0 = [q for q, e in Nn if sp.Poly(q, b, l, p).total_degree() > 2][0]
Jn = sp.expand(num(J))
mode = sys.argv[1]
if mode == 'F':
    pF = sp.solve(Ff, p)[0]
    print('F =', Ff, '-> p =', pF)
    JF = sp.factor(num(Jn.subs(p, pF)))
    EJF = sp.factor(num(num(E(Jn)).subs(p, pF)))
    print('J|F, EJ|F computed', f'{time.time()-t0:.1f}s', flush=True)
    a, c = fl(sp.expand(JF)), fl(sp.expand(EJF))
    print('degrees in l:', a.degrees()[1], c.degrees()[1], flush=True)
    r = a.resultant(c, 'l')
    print('Res_l(J|F, EJ|F): zero?', r.is_zero(), f'{time.time()-t0:.1f}s', flush=True)
    rs, rem = strip(r)
    print('degree in b', sp.Poly(sp.sympify(str(r).replace('^','**')), b).degree(), '; after removing guards', rs.degree(), rem)
    print('factors of the stripped resultant (degrees):', [(sp.degree(q, b), e) for q, e in sp.factor_list(rs.as_expr())[1]])
elif mode == 'G':
    EG = sp.expand(num(E(G0)))
    print('G0 degrees (b,l,p):', sp.Poly(G0, b, l, p).degree_list(), ' EG0:', sp.Poly(EG, b, l, p).degree_list(), ' J:', sp.Poly(Jn, b, l, p).degree_list(), flush=True)
    g, eg, jj = fl(G0), fl(EG), fl(Jn)
    r1 = g.resultant(eg, 'l'); print('r1 = Res_l(G0, EG0) degrees', r1.degrees(), f'{time.time()-t0:.1f}s', flush=True)
    r2 = g.resultant(jj, 'l'); print('r2 = Res_l(G0, J) degrees', r2.degrees(), f'{time.time()-t0:.1f}s', flush=True)
    # remove content factors that are guards / common factors
    gg = r1.gcd(r2)
    print('gcd(r1, r2) degrees:', gg.degrees(), str(gg)[:200], flush=True)
    r = r1.resultant(r2, 'p')
    print('Res_p(r1, r2): zero?', r.is_zero(), f'{time.time()-t0:.1f}s', flush=True)
    if not r.is_zero():
        rs, rem = strip(r)
        print('degree in b', r.degrees()[0], '; after removing guards', rs.degree(), rem)
elif mode == 'const':
    # b constant, b not in {0,1,4}: p = l/2, E(2p - l) = 0 -> 2V - U = 0; l moving or fixed (U + l = 0)
    sub = {p: l/2}
    polys = {'N': num(N.subs(sub)), 'J': num(Jn.subs(sub)), 'T': num((2*V - U).subs(sub)), 'Fix': num((U + l).subs(sub))}
    for k, v in polys.items():
        print(k, 'degrees (b, l):', sp.Poly(v, b, l).degree_list())
    coeffs = []
    for k in ('N', 'J', 'T'):
        coeffs += sp.Poly(polys[k], l).coeffs()
    gc = coeffs[0]
    for c in coeffs[1:]:
        gc = sp.gcd(gc, c)
    print('l moving: gcd of all l-coefficients of N, J, 2V-U at p = l/2:', sp.factor(gc))
    # l constant: fixed point; resultants in l of Fix with N, J, T
    ctx2 = flint.fmpz_mpoly_ctx.get(('b', 'l'), 'lex')
    def fl2(e):
        P = sp.Poly(sp.expand(e), b, l)
        return ctx2.from_dict({m: int(c) for m, c in P.terms()})
    fx = fl2(polys['Fix'])
    rs = []
    for k in ('N', 'J', 'T'):
        r = fx.resultant(fl2(polys[k]), 'l')
        rs.append(sp.Poly(sp.sympify(str(r).replace('^', '**')), b))
        print(f'Res_l(U + l, {k}) degree {rs[-1].degree()}', flush=True)
    gcd = rs[0]
    for r in rs[1:]:
        gcd = sp.gcd(gcd, r)
    print('l fixed: gcd of the three resultants:', sp.factor(gcd.as_expr()))
    print('  (each root must be checked: guards b, b-1, b-4, or leading coefficients of U + l)')
    print('  leading coefficient of Fix in l:', sp.factor(sp.Poly(polys['Fix'], l).LC()))
print(f'done {time.time()-t0:.1f}s')
