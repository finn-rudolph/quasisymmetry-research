"""X85 brief, first test, step 3: places of the constant-curvature level-4 curve over P = infinity (X73's method).
Along a non-helical orbit T is algebraic over C(P) (step 2), so there is a place with P -> infinity; write
T ~ tau P^a. For a < 2, P' ~ P^2 and T1 ~ a tau P^(a+1); for a = 2, P' ~ mu P^2 with mu = 1 + 2 nu tau/k0^2,
T1 ~ 2 tau mu P^3; for a > 2, P' ~ 2 nu tau P^a/k0^2, T1 ~ a tau P^(a-1) P'.
Leading balance of T*T'' (= T*T2cc), R1, R2 on each regime; exact (sympy) on the top forms from cc_system.py.
"""
import time
from fractions import Fraction

import sympy as sp

src = open('swarm/X85/brief/cc_system.py').read()
exec(src.split("with open('swarm/X85/brief/runs/cc_system.txt'")[0])
iT1, iP0, iT0, iTi = idx['T1'], idx['P0'], idx['T0'], idx['Ti']
syms = {n: sp.Symbol(n) for n in names}


def clear_Ti(p):
    return red(p * T0 ** p.degrees()[iTi])


def to_sp(p):
    out = 0
    for m, c in p.to_dict().items():
        t = sp.Rational(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                t *= syms[names[i]] ** int(e)
        out += t
    return out


T2p, R1p, R2p = clear_Ti(red(T0 * T2cc)), clear_Ti(R1), clear_Ti(R2)


def wtop(p, wT0, wT1):
    best, out = None, {}
    for m, c in p.to_dict().items():
        w = int(m[iP0]) + wT0 * int(m[iT0]) + wT1 * int(m[iT1])
        if best is None or w > best:
            best, out = w, {m: c}
        elif w == best:
            out[m] = c
    return best, to_sp(ctx.from_dict(out))


P, T, U = syms['P0'], syms['T0'], syms['T1']
k, n, L_ = syms['k0'], syms['nu'], syms['L']
tau, a, mu = sp.symbols('tau a mu')

# (i) algebraicity for all constants: top forms at a = 1/2 have full T1-degree; their resultant
_, r1 = wtop(R1p, Fraction(1, 2), Fraction(3, 2))
_, r2 = wtop(R2p, Fraction(1, 2), Fraction(3, 2))
print('(i) T1-degrees of the a = 1/2 top forms:', sp.degree(r1, U), sp.degree(r2, U), '(full: 3, 4)')
res = sp.factor(sp.resultant(r1, r2, U))
print('(i) Res_T1 of the a = 1/2 top forms:', res, flush=True)

# (ii) 0 < a < 2: T*T'' top form, with T = tau P^a, T1 = a tau P^(a+1), T'' = a (a+1) tau P^(a+2)
for aa in (Fraction(1, 2), Fraction(1), Fraction(3, 2)):
    _, t2 = wtop(T2p, aa, aa + 1)
    print('(ii) a = %s: top of T*T2cc = %s' % (aa, t2))
_, t2 = wtop(T2p, Fraction(1), Fraction(2))
lhs = a * (a + 1)
rhs = sp.expand(t2.subs({T: 1, U: a, P: 1}))     # homogeneous: divide out tau^2 P^(2a+2)
print('(ii) 0 < a < 2: T*T\'\' balance  a(a+1) = %s  ->  %s' % (rhs, sp.factor(lhs - rhs)), flush=True)
# a = 1: R1, R2 top forms at T = tau P, T1 = tau P^2
_, r1a1 = wtop(R1p, Fraction(1), Fraction(2))
_, r2a1 = wtop(R2p, Fraction(1), Fraction(2))
f1 = sp.factor(sp.expand(r1a1.subs({T: tau * P, U: tau * P ** 2})))
f2 = sp.factor(sp.expand(r2a1.subs({T: tau * P, U: tau * P ** 2})))
print('(ii) a = 1: R1 top ->', f1)
print('(ii) a = 1: R2 top ->', f2)
print('(ii) a = 1: R2 top at tau = i:', sp.simplify(f2.subs(tau, sp.I)), flush=True)

# (iii) a = 2: P' ~ mu P^2, mu = 1 + 2 nu tau L^2; T = tau P^2, T1 = 2 tau mu P^3, T'' = 6 tau mu^2 P^4
_, t2a2 = wtop(T2p, Fraction(2), Fraction(3))
_, r1a2 = wtop(R1p, Fraction(2), Fraction(3))
_, r2a2 = wtop(R2p, Fraction(2), Fraction(3))
taus = sp.solve(sp.Eq(mu, 1 + 2 * n * tau * L_ ** 2), tau)[0]
sub2 = {T: tau * P ** 2, U: 2 * tau * mu * P ** 3}
bal = sp.expand(T * 6 * tau * mu ** 2 * P ** 4 - t2a2).subs(sub2)
bal = sp.factor(sp.expand(bal.subs(tau, taus)))
print('(iii) a = 2: T*T\'\' - top =', bal)
print('(iii) a = 2: R1 top ->', sp.factor(sp.expand(r1a2.subs(sub2).subs(tau, taus))))
print('(iii) a = 2: R2 top ->', sp.factor(sp.expand(r2a2.subs(sub2).subs(tau, taus))), flush=True)

# (iv) a > 2: T1 ~ a tau P^(a-1) P', P' ~ 2 nu tau L^2 P^a: weight of T1 = 2a - 1
for aa in (Fraction(5, 2), Fraction(3), Fraction(4)):
    for nm, p in (('T*T2cc', T2p), ('R1', R1p), ('R2', R2p)):
        w, tf = wtop(p, aa, 2 * aa - 1)
        print('(iv) a = %s: top of %s (weight %s): %s' % (aa, nm, w, tf))

# (v) a <= 0: the constants enter (T bounded as P -> infinity)
for aa in (Fraction(0), Fraction(-1, 4), Fraction(-1)):
    for nm, p in (('T*T2cc', T2p), ('R1', R1p)):
        w, tf = wtop(p, aa, aa + 1)
        cons = sorted(str(s) for s in tf.free_symbols if str(s) in CON)
        print('(v) a = %s: top of %s: %d terms, constants %s' % (aa, nm, len(sp.Add.make_args(tf)), cons))
_, t2a0 = wtop(T2p, Fraction(0), Fraction(1))
print('(v) a = 0: top of T*T2cc =', sp.collect(sp.expand(t2a0), [P, U]), flush=True)
