# Exact check: at zero constants, D(X0) = E(X0) at X0 = (t,c,d,a,u,v,eta) = (-1/4,-1/2,-1/2,0,1,1,0),
# E = weighted Euler field with weights (-2,1,1,1,1,1,2). Also D along the orbit X(l) = l.X0.
import re, sys
import sympy as sp
exec(open(sys.argv[2]).read().split("zero = {")[0])   # reuse the decoder of ray2.py (tables)
zero = {S[n]: 0 for n in names[10:]}
inv = {S['ti']: 1/t, S['ci']: 1/c, S['di']: 1/d}
F = {k: sp.expand(tables['D_'+k].subs(zero).subs(inv)) for k in ['t','c','d','a','u','v','e']}
R = sp.Rational
X0 = {t: R(-1,4), c: R(-1,2), d: R(-1,2), a: 0, u: 1, v: 1, e: 0}
w = {t:-2, c:1, d:1, a:1, u:1, v:1, e:2}
print('D(X0) =', [F[k].subs(X0) for k in 'tcdauve'])
print('E(X0) =', [w[x]*X0[x] for x in [t,c,d,a,u,v,e]])
l = sp.Symbol('l')
Xl = {x: l**w[x]*X0[x] for x in X0}
print('D(X(l)) - l*E(X(l)) =', [sp.simplify(F[k].subs(Xl) - l*w[x]*Xl[x]) for k, x in zip('tcdauve', [t,c,d,a,u,v,e])])
