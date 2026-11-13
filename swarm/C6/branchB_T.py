"""Branch B general C: R1 (gauss/e_tt), R2 (cod_b), R4 (D_t R1 with U_st, U_tt from e_st, e_tt), all linear in U_s.
T = Res_{U_s}(R1,R2), T4 = Res_{U_s}(R1,R4): polynomials in (U, U_t).  Numeric random profile jets: Newton polygons
(exploration).  usage: branchB_T.py [seed] [C=0?]"""
import sympy as sp, pickle, random, sys
from jets2 import Dt
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb')); R1 = pickle.load(open('swarm/C6/branchB_R1.pkl', 'rb'))
U, Us, Ut, Ust, Utt = sp.symbols('U_00 U_10 U_01 U_11 U_02')
def lin(e, v):
    p = sp.Poly(e, v); assert p.degree() == 1
    return p.all_coeffs()
a1, a0 = lin(d['e_tt'], Utt); s1, s0 = lin(d['e_st'], Ust)
assert sp.expand(a1 - s1) == 0
cb = sp.Poly(d['cod_b'], Ust, Utt)
c11, c02, c00 = [cb.coeff_monomial(m) for m in ((1, 0), (0, 1), (0, 0))]
DR1 = Dt(R1); p4 = sp.Poly(DR1, Ust, Utt)
d11, d02, d00 = [p4.coeff_monomial(m) for m in ((1, 0), (0, 1), (0, 0))]
syms = set().union(*[e.free_symbols for e in (R1, DR1, d['e_tt'], d['e_st'], d['cod_b'])]) - {U, Us, Ut, Ust, Utt}
random.seed(seed)
val = {x: sp.Rational(random.randint(1, 9), random.randint(1, 5)) * random.choice([1, -1]) for x in sorted(syms, key=str)}
val[sp.Symbol('b_0')] = sp.Rational(7, 3)
if len(sys.argv) > 2:
    for k in sys.argv[2:]:
        nm, v = k.split('='); val[sp.Symbol(nm)] = sp.Rational(v)
Nn = lambda e: sp.expand(e.subs(val))
r1 = Nn(R1); A1, A0 = lin(r1, Us)
r2 = sp.expand(Nn(c11) * (-Nn(s0)) + Nn(c02) * (-Nn(a0)) + Nn(c00) * Nn(a1))
r4 = sp.expand(Nn(d11) * (-Nn(s0)) + Nn(d02) * (-Nn(a0)) + Nn(d00) * Nn(a1))
def res(r):
    B1, B0 = lin(r, Us)
    return sp.factor(sp.expand(B0 * A1 - B1 * A0))
out = {}
for nm, r in (('T (cod_b)', r2), ('T4 (D_t R1)', r4)):
    Tn = res(r)
    fl = sp.factor_list(Tn)[1]
    print(nm, 'factors [degU, degUt, mult]:', [(sp.degree(f, U), sp.degree(f, Ut), k) for f, k in fl])
    main = max(fl, key=lambda fk: sp.degree(fk[0], Ut))[0]
    p = sp.Poly(main, Ut)
    print('    main factor: per power of U_t (top deg in U, low deg in U):', [(m[0], sp.degree(c, U), sp.Poly(c, U).monoms()[-1][0]) for m, c in p.terms()])
    out[nm] = main
pickle.dump(out, open('swarm/C6/branchB_T_num%d.pkl' % seed, 'wb'))
g = sp.gcd(sp.Poly(out['T (cod_b)'], U, Ut), sp.Poly(out['T4 (D_t R1)'], U, Ut))
print('gcd(T, T4) degree:', g.total_degree())
rs = sp.resultant(out['T (cod_b)'], out['T4 (D_t R1)'], Ut)
print('Res_{U_t}(T,T4): degree in U =', sp.degree(rs, U), ' factor degrees:', [(sp.degree(f, U), k) for f, k in sp.factor_list(rs)[1]])
