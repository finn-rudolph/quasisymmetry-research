"""X85 brief, first test, step 4: the face a = 0 (T -> T* != 0 as P -> infinity) at level 4, top order only.
With T = T* + c P^(-r), r > 0, T1 = o(P), so the top-order conditions are the P^2-coefficient K2(T*) of T*T2cc,
the P^4-coefficient of R1 and the P^6-coefficient of R2, all at T1 = 0. How many conditions on the constants?
"""
import sympy as sp

src = open('swarm/X85/brief/cc_faces.py').read()
exec(src.split('# (i) algebraicity')[0])
Ts = sp.Symbol('Ts')
K2 = sp.expand(to_sp(T2p)).coeff(P, 2).subs(U, 0).subs(T, Ts)
A4 = sp.expand(to_sp(R1p)).coeff(P, 4).subs(U, 0).subs(T, Ts)
A6 = sp.expand(to_sp(R2p)).coeff(P, 6).subs(U, 0).subs(T, Ts)
for nm, e in (('K2', K2), ('R1_P4', A4), ('R2_P6', A6)):
    cons = sorted(str(s) for s in e.free_symbols if str(s) in CON)
    print('(vi) %s(T*): degree %d in T*, constants %s' % (nm, sp.degree(e, Ts), cons))
print('(vi) K2 =', sp.collect(K2, Ts))
# generic count: at random constants, common roots of K2, R1_P4, R2_P6?
import random
rng = random.Random(1)
allc = [s for s in (K2 + A4 + A6).free_symbols if s != Ts]
for trial in range(2):
    val = {s: sp.Rational(rng.randint(-9, 9), rng.randint(1, 4)) for s in allc}
    val[syms['L']] = 1 / val[syms['k0']] if val[syms['k0']] != 0 else 1
    val[syms['nui']] = 1 / val[syms['nu']] if val[syms['nu']] != 0 else 1
    g1 = sp.gcd(sp.Poly(K2.subs(val), Ts), sp.Poly(A4.subs(val), Ts))
    print('(vi) random constants: gcd(K2, R1_P4) degree', g1.degree())
r = sp.resultant(sp.Poly(K2, Ts), sp.Poly(A4, Ts))
r = sp.factor(sp.expand(r.subs(syms['L'], 1 / syms['k0']).subs(syms['nui'], 1 / syms['nu'])))
print('(vi) Res_T*(K2, R1_P4) =', r if len(str(r)) < 1500 else str(r)[:1500] + ' ...')
